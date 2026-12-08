#!/usr/bin/env python3
"""Drive do estudio: puxa o bruto e entrega o final pela pasta "IA DE EDICAO".

Funciona igual no PC (WSL) e na nuvem: fala direto com a API do Google Drive,
so com a biblioteca padrao do Python (sem rclone, sem pip).

Uso:
  drive.py login                         # 1x por maquina: autoriza a conta do Felipe
  drive.py doctor                        # confere token e pasta raiz
  drive.py listar [--emp NOME]           # brutos ainda nao puxados
  drive.py puxar <job> --emp NOME [--arquivo NOME | --id ID]
  drive.py entregar <job> ARQUIVO... --emp NOME [--data AAAA-MM-DD]

Layout no Drive (SUPOSICAO v1, segue o que ja existe na pasta):
  IA DE EDICAO/<EMP>/                     <- bruto (video solto aqui ou em <EMP>/BRUTOS/)
  IA DE EDICAO/<EMP> - ENTREGA <data>/    <- final + capa (igual "FLOYD - ENTREGA 2026-11-12")

Local:
  ~/Downloads/editonny/<job>/bruto/<arquivo>   (ou $EDITONNY_HOME/<job>/...)
  ~/Downloads/editonny/<job>/drive.json        prova: ids, md5, links
  ~/Downloads/editonny/_drive/puxados.json     o que ja foi puxado (nao puxa 2x)

Credenciais (nunca no git):
  ~/.config/diretor-imob/drive-oauth.json  {"client_id","client_secret","refresh_token"}
  ou env DRIVE_OAUTH_JSON com o mesmo JSON (nuvem).
"""
import argparse
import datetime
import hashlib
import http.server
import json
import os
import pathlib
import secrets
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT_FOLDER_ID = os.environ.get("DRIVE_ROOT_ID", "19LR6s68DkEnbILD8rhZ5qeSIy7up5IYC")  # IA DE EDICAO
JOBS = pathlib.Path(os.environ.get("EDITONNY_HOME", pathlib.Path.home() / "Downloads" / "editonny"))
CRED = pathlib.Path(os.environ.get("DRIVE_OAUTH_FILE",
                                   pathlib.Path.home() / ".config" / "diretor-imob" / "drive-oauth.json"))
API = "https://www.googleapis.com/drive/v3"
UPLOAD = "https://www.googleapis.com/upload/drive/v3/files"
TOKEN_URL = "https://oauth2.googleapis.com/token"
SCOPE = "https://www.googleapis.com/auth/drive"
FOLDER = "application/vnd.google-apps.folder"
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".mkv", ".avi", ".webm"}
MIME = {".mp4": "video/mp4", ".mov": "video/quicktime", ".png": "image/png",
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".md": "text/markdown", ".pdf": "application/pdf"}
CHUNK = 8 * 1024 * 1024  # multiplo de 256 KiB, exigido pelo upload retomavel


class DriveError(RuntimeError):
    pass


# ---------- credenciais ----------

def load_cred():
    raw = os.environ.get("DRIVE_OAUTH_JSON")
    if not raw and CRED.exists():
        raw = CRED.read_text()
    if not raw:
        raise DriveError(f"sem credencial: rode `drive.py login` ou defina DRIVE_OAUTH_JSON ({CRED})")
    cred = json.loads(raw)
    for k in ("client_id", "client_secret", "refresh_token"):
        if not cred.get(k):
            raise DriveError(f"credencial sem '{k}'")
    return cred


def _post_form(url, data):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode(), method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise DriveError(f"OAuth {e.code}: {e.read().decode(errors='replace')[:300]}") from None


class Drive:
    """Cliente minimo da API v3. `http` e injetavel pra teste."""

    def __init__(self, cred=None, http=None):
        self.cred = cred
        self._token = None
        self.http = http or self._urllib

    # -- transporte --
    def token(self):
        if self._token is None:
            c = self.cred or load_cred()
            self._token = _post_form(TOKEN_URL, {
                "client_id": c["client_id"], "client_secret": c["client_secret"],
                "refresh_token": c["refresh_token"], "grant_type": "refresh_token"})["access_token"]
        return self._token

    def _urllib(self, method, url, headers=None, body=None, stream_to=None):
        h = {"Authorization": f"Bearer {self.token()}", **(headers or {})}
        req = urllib.request.Request(url, data=body, headers=h, method=method)
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                if stream_to is not None:
                    while True:
                        buf = r.read(CHUNK)
                        if not buf:
                            break
                        stream_to.write(buf)
                    return r.status, dict(r.headers), None
                data = r.read()
                return r.status, dict(r.headers), data
        except urllib.error.HTTPError as e:
            if e.code == 308:  # upload retomavel: pedaco aceito
                return 308, dict(e.headers), b""
            raise DriveError(f"Drive {e.code} {method} {url.split('?')[0]}: "
                             f"{e.read().decode(errors='replace')[:300]}") from None

    def _json(self, method, url, payload=None, headers=None):
        body = json.dumps(payload).encode() if payload is not None else None
        hdr = {"Content-Type": "application/json; charset=UTF-8", **(headers or {})} if body else headers
        _, _, data = self.http(method, url, hdr, body)
        return json.loads(data) if data else {}

    # -- operacoes --
    def ls(self, parent, only_folders=False):
        q = f"'{parent}' in parents and trashed = false"
        if only_folders:
            q += f" and mimeType = '{FOLDER}'"
        out, page = [], None
        while True:
            params = {"q": q, "pageSize": 1000, "supportsAllDrives": "true",
                      "includeItemsFromAllDrives": "true",
                      "fields": "nextPageToken,files(id,name,mimeType,size,md5Checksum,modifiedTime,webViewLink)"}
            if page:
                params["pageToken"] = page
            r = self._json("GET", f"{API}/files?{urllib.parse.urlencode(params)}")
            out += r.get("files", [])
            page = r.get("nextPageToken")
            if not page:
                return out

    def find_folder(self, parent, name):
        want = norm(name)
        for f in self.ls(parent, only_folders=True):
            if norm(f["name"]) == want:
                return f
        return None

    def ensure_folder(self, parent, name):
        f = self.find_folder(parent, name)
        if f:
            return f
        return self._json("POST", f"{API}/files?supportsAllDrives=true&fields=id,name,webViewLink",
                          {"name": name, "mimeType": FOLDER, "parents": [parent]})

    def download(self, file_id, dest: pathlib.Path):
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(dest.suffix + ".part")
        with open(tmp, "wb") as fh:
            self.http("GET", f"{API}/files/{file_id}?alt=media&supportsAllDrives=true", None, None, fh)
        tmp.replace(dest)
        return dest

    def upload(self, path: pathlib.Path, parent, mime="video/mp4", name=None):
        size = path.stat().st_size
        meta = json.dumps({"name": name or path.name, "parents": [parent]}).encode()
        _, headers, _ = self.http("POST", f"{UPLOAD}?uploadType=resumable&supportsAllDrives=true"
                                  "&fields=id,name,size,md5Checksum,webViewLink",
                                  {"Content-Type": "application/json; charset=UTF-8",
                                   "X-Upload-Content-Type": mime,
                                   "X-Upload-Content-Length": str(size)}, meta)
        session = {k.lower(): v for k, v in headers.items()}.get("location")
        if not session:
            raise DriveError("Drive nao devolveu a URL de upload")
        sent = 0
        with open(path, "rb") as fh:
            while True:
                buf = fh.read(CHUNK)
                end = sent + len(buf) - 1
                rng = f"bytes {sent}-{end}/{size}" if buf else f"bytes */{size}"
                status, _, data = self.http("PUT", session, {"Content-Range": rng,
                                                             "Content-Length": str(len(buf))}, buf)
                sent += len(buf)
                if status in (200, 201):
                    return json.loads(data)
                if not buf:
                    raise DriveError("upload terminou sem resposta final do Drive")


# ---------- regras do estudio ----------

def norm(s):
    """Compara nome de pasta sem caixa, acento nem espaco sobrando ("ATMOSFERA JAGUARÉ " == "atmosfera jaguare")."""
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return " ".join(s.lower().split())


def is_video(f):
    return f.get("mimeType", "").startswith("video/") or pathlib.Path(f["name"]).suffix.lower() in VIDEO_EXT


def entrega_name(emp, data):
    return f"{emp.strip().upper()} - ENTREGA {data}"


def manifest_path():
    return JOBS / "_drive" / "puxados.json"


def load_manifest():
    p = manifest_path()
    return json.loads(p.read_text()) if p.exists() else {}


def save_json(p: pathlib.Path, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2))
    tmp.replace(p)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(CHUNK), b""):
            h.update(b)
    return h.hexdigest()


def emp_folder(d, emp):
    f = d.find_folder(ROOT_FOLDER_ID, emp)
    if not f:
        names = sorted(x["name"].strip() for x in d.ls(ROOT_FOLDER_ID, only_folders=True))
        raise DriveError(f"pasta '{emp}' nao existe em IA DE EDICAO. Tem: {', '.join(names)}")
    return f


def brutos(d, emp):
    """Videos soltos em <EMP>/ e em <EMP>/BRUTOS/ (nao desce em entregas nem subpastas de trabalho)."""
    folder = emp_folder(d, emp)
    files = [f for f in d.ls(folder["id"]) if f["mimeType"] != FOLDER and is_video(f)]
    sub = d.find_folder(folder["id"], "BRUTOS")
    if sub:
        files += [f for f in d.ls(sub["id"]) if f["mimeType"] != FOLDER and is_video(f)]
    return files


def job_drive(job):
    p = JOBS / job / "drive.json"
    return p, (json.loads(p.read_text()) if p.exists() else {"job": job})


# ---------- comandos ----------

def cmd_listar(d, a):
    seen = load_manifest()
    emps = [a.emp] if a.emp else [f["name"].strip() for f in d.ls(ROOT_FOLDER_ID, only_folders=True)
                                  if " - ENTREGA " not in f["name"].upper()]
    novos = []
    for emp in emps:
        for f in brutos(d, emp):
            if f["id"] not in seen:
                novos.append((emp, f))
    for emp, f in novos:
        mb = int(f.get("size", 0)) / 1e6
        print(f"{emp}\t{f['name']}\t{mb:.0f} MB\t{f['id']}")
    if not novos:
        print("nenhum bruto novo")
    return novos


def cmd_puxar(d, a):
    files = brutos(d, a.emp)
    if a.id:
        files = [f for f in files if f["id"] == a.id]
    elif a.arquivo:
        files = [f for f in files if f["name"] == a.arquivo]
    else:
        seen = load_manifest()
        files = [f for f in files if f["id"] not in seen]
    if len(files) != 1:
        nomes = ", ".join(f["name"] for f in files) or "nenhum"
        raise DriveError(f"preciso de exatamente 1 bruto em '{a.emp}', achei: {nomes}. Use --arquivo ou --id.")
    f = files[0]
    dest = JOBS / a.job / "bruto" / f["name"]
    if dest.exists() and f.get("md5Checksum") and md5(dest) == f["md5Checksum"]:
        print(f"ja estava aqui: {dest}")
    else:
        d.download(f["id"], dest)
        if f.get("md5Checksum") and md5(dest) != f["md5Checksum"]:
            dest.unlink()
            raise DriveError(f"md5 nao bate em {f['name']}: download corrompido, apaguei. Rode de novo.")
    p, info = job_drive(a.job)
    info.update(emp=a.emp, bruto={"id": f["id"], "name": f["name"], "md5": f.get("md5Checksum"),
                                  "link": f.get("webViewLink"), "local": str(dest),
                                  "puxado_em": datetime.datetime.now().isoformat(timespec="seconds")})
    save_json(p, info)
    seen = load_manifest()
    seen[f["id"]] = {"job": a.job, "emp": a.emp, "name": f["name"]}
    save_json(manifest_path(), seen)
    print(dest)
    return dest


def cmd_entregar(d, a):
    data = a.data or datetime.date.today().isoformat()
    paths = [pathlib.Path(x) for x in a.arquivos]
    for x in paths:
        if not x.is_file():
            raise DriveError(f"arquivo nao existe: {x}")
    pasta = d.ensure_folder(ROOT_FOLDER_ID, entrega_name(a.emp, data))
    ja = {f["name"]: f for f in d.ls(pasta["id"])}
    p, info = job_drive(a.job)
    info.setdefault("entregas", [])
    for x in paths:
        old = ja.get(x.name)
        if old and old.get("md5Checksum") == md5(x):
            up = old
            print(f"ja no Drive: {x.name}")
        else:
            name = x.name
            if old:  # nunca sobrescreve entrega: versiona
                name = f"{x.stem}-{datetime.datetime.now():%H%M}{x.suffix}"
            mime = MIME.get(x.suffix.lower(), "application/octet-stream")
            up = d.upload(x, pasta["id"], mime, name)
        info["entregas"].append({"name": up["name"], "id": up["id"], "link": up.get("webViewLink"),
                                 "pasta": pasta.get("webViewLink"),
                                 "em": datetime.datetime.now().isoformat(timespec="seconds")})
        print(f"{up['name']}\t{up.get('webViewLink', '')}")
    save_json(p, info)
    print(f"pasta: {pasta.get('webViewLink', pasta['id'])}")


def cmd_doctor(d, a):
    meta = d._json("GET", f"{API}/files/{ROOT_FOLDER_ID}?supportsAllDrives=true&fields=id,name,capabilities(canAddChildren)")
    print(f"ok: token valido, raiz '{meta['name']}', pode criar pasta: {meta['capabilities']['canAddChildren']}")


def cmd_login(_d, a):
    """OAuth de app instalado com retorno em localhost. Roda 1x no PC; o JSON salvo vira o segredo da nuvem."""
    cid = a.client_id or input("client_id: ").strip()
    csec = a.client_secret or input("client_secret: ").strip()
    state = secrets.token_urlsafe(16)
    got = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(self.path).query))
            if q.get("state") == state:
                got.update(q)
            self.send_response(200)
            self.end_headers()
            self.wfile.write("Pronto. Pode fechar esta aba.".encode())

        def log_message(self, *_):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    redirect = f"http://127.0.0.1:{srv.server_port}"
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
        "client_id": cid, "redirect_uri": redirect, "response_type": "code", "scope": SCOPE,
        "access_type": "offline", "prompt": "consent", "state": state})
    print("Abra no navegador e autorize:\n" + url)
    while "code" not in got and "error" not in got:
        srv.handle_request()
    if "error" in got:
        raise DriveError(f"autorizacao negada: {got['error']}")
    tok = _post_form(TOKEN_URL, {"code": got["code"], "client_id": cid, "client_secret": csec,
                                 "redirect_uri": redirect, "grant_type": "authorization_code"})
    CRED.parent.mkdir(parents=True, exist_ok=True)
    CRED.write_text(json.dumps({"client_id": cid, "client_secret": csec,
                                "refresh_token": tok["refresh_token"]}))
    os.chmod(CRED, 0o600)
    print(f"salvo em {CRED}")


def main(argv=None, drive=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("login"); s.add_argument("--client-id"); s.add_argument("--client-secret")
    sub.add_parser("doctor")
    s = sub.add_parser("listar"); s.add_argument("--emp")
    s = sub.add_parser("puxar"); s.add_argument("job"); s.add_argument("--emp", required=True)
    s.add_argument("--arquivo"); s.add_argument("--id")
    s = sub.add_parser("entregar"); s.add_argument("job"); s.add_argument("arquivos", nargs="+")
    s.add_argument("--emp", required=True); s.add_argument("--data")
    a = ap.parse_args(argv)
    fn = {"login": cmd_login, "doctor": cmd_doctor, "listar": cmd_listar,
          "puxar": cmd_puxar, "entregar": cmd_entregar}[a.cmd]
    try:
        return fn(drive or Drive(), a)
    except DriveError as e:
        print(f"ERRO: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
