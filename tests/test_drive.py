"""Testes do .claude/tools/drive.py com um Drive falso em memoria (sem rede)."""
import hashlib
import importlib.util
import json
import pathlib
import sys

import pytest

SPEC = importlib.util.spec_from_file_location(
    "drive", pathlib.Path(__file__).resolve().parents[1] / ".claude" / "tools" / "drive.py")
drive = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(drive)
ROOT = drive.ROOT_FOLDER_ID


class FakeDrive(drive.Drive):
    def __init__(self):
        super().__init__(cred={}, http=lambda *a: None)
        self.files, self.n = {}, 0

    def add(self, name, parent, data=None, folder=False):
        self.n += 1
        fid = f"id{self.n}"
        f = {"id": fid, "name": name, "parents": [parent], "webViewLink": f"https://drive/{fid}",
             "mimeType": drive.FOLDER if folder else ("video/mp4" if name.endswith(".mp4") else "image/png")}
        if data is not None:
            f.update(data=data, size=str(len(data)), md5Checksum=hashlib.md5(data).hexdigest())
        self.files[fid] = f
        return f

    def ls(self, parent, only_folders=False):
        return [f for f in self.files.values() if parent in f["parents"]
                and (not only_folders or f["mimeType"] == drive.FOLDER)]

    def ensure_folder(self, parent, name):
        return self.find_folder(parent, name) or self.add(name, parent, folder=True)

    def download(self, fid, dest):
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(self.files[fid]["data"])
        return dest

    def upload(self, path, parent, mime="video/mp4", name=None):
        return self.add(name or path.name, parent, path.read_bytes())


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(drive, "JOBS", tmp_path)
    d = FakeDrive()
    emp = d.add("ATMOSFERA JAGUARÉ ", ROOT, folder=True)
    d.add("bruto1.mp4", emp["id"], b"video-1")
    sub = d.add("BRUTOS", emp["id"], folder=True)
    d.add("bruto2.mp4", sub["id"], b"video-2")
    d.add("capa.png", emp["id"], b"png")  # nao e video
    d.add("FLOYD - ENTREGA 2026-11-12", ROOT, folder=True)
    return d, tmp_path


def run(d, *argv):
    return drive.main(list(argv), drive=d)


def test_listar_acha_videos_soltos_e_em_brutos_e_ignora_entregas(env, capsys):
    d, _ = env
    novos = run(d, "listar")
    assert sorted(f["name"] for _, f in novos) == ["bruto1.mp4", "bruto2.mp4"]


def test_nome_de_pasta_ignora_acento_caixa_e_espaco(env):
    d, _ = env
    assert len(drive.brutos(d, "atmosfera jaguare")) == 2


def test_puxar_exige_um_so_bruto(env):
    d, _ = env
    with pytest.raises(SystemExit):
        run(d, "puxar", "job1", "--emp", "ATMOSFERA JAGUARÉ")


def test_puxar_grava_prova_e_nao_lista_de_novo(env):
    d, home = env
    dest = run(d, "puxar", "job1", "--emp", "atmosfera jaguare", "--arquivo", "bruto1.mp4")
    assert dest == home / "job1" / "bruto" / "bruto1.mp4" and dest.read_bytes() == b"video-1"
    info = json.loads((home / "job1" / "drive.json").read_text())
    assert info["bruto"]["name"] == "bruto1.mp4" and info["bruto"]["md5"]
    assert [f["name"] for _, f in run(d, "listar")] == ["bruto2.mp4"]
    # sem --arquivo, sobra 1 novo: puxa ele
    assert run(d, "puxar", "job2", "--emp", "atmosfera jaguare").name == "bruto2.mp4"


def test_puxar_md5_errado_apaga_e_falha(env, monkeypatch):
    d, home = env
    monkeypatch.setattr(d, "download", lambda fid, dest: (dest.parent.mkdir(parents=True, exist_ok=True),
                                                          dest.write_bytes(b"corrompido"))[1])
    with pytest.raises(SystemExit):
        run(d, "puxar", "job1", "--emp", "atmosfera jaguare", "--arquivo", "bruto1.mp4")
    assert not (home / "job1" / "bruto" / "bruto1.mp4").exists()


def test_entregar_cria_pasta_no_padrao_e_nunca_sobrescreve(env, tmp_path):
    d, home = env
    final = tmp_path / "final.mp4"
    final.write_bytes(b"v1")
    run(d, "entregar", "job1", str(final), "--emp", "Atmosfera Jaguaré", "--data", "2026-12-08")
    pasta = d.find_folder(ROOT, "ATMOSFERA JAGUARÉ - ENTREGA 2026-12-08")
    assert pasta and [f["name"] for f in d.ls(pasta["id"])] == ["final.mp4"]
    run(d, "entregar", "job1", str(final), "--emp", "Atmosfera Jaguaré", "--data", "2026-12-08")
    assert len(d.ls(pasta["id"])) == 1  # mesmo md5: nao sobe de novo
    final.write_bytes(b"v2")
    run(d, "entregar", "job1", str(final), "--emp", "Atmosfera Jaguaré", "--data", "2026-12-08")
    nomes = sorted(f["name"] for f in d.ls(pasta["id"]))
    assert len(nomes) == 2 and "final.mp4" in nomes and any(n.startswith("final-") for n in nomes)
    info = json.loads((home / "job1" / "drive.json").read_text())
    assert len(info["entregas"]) == 3 and all(e["link"] for e in info["entregas"])


def test_upload_retomavel_manda_em_pedacos(tmp_path, monkeypatch):
    monkeypatch.setattr(drive, "CHUNK", 4)
    f = tmp_path / "x.mp4"
    f.write_bytes(b"0123456789")
    calls = []

    def http(method, url, headers=None, body=None, stream_to=None):
        calls.append((method, headers, body))
        if method == "POST":
            return 200, {"Location": "https://up/session"}, b""
        end = int(headers["Content-Range"].split("-")[1].split("/")[0])
        if end == 9:
            return 200, {}, json.dumps({"id": "new", "name": "x.mp4"}).encode()
        return 308, {}, b""

    out = drive.Drive(cred={}, http=http).upload(f, "pasta")
    assert out["id"] == "new"
    assert [c[1]["Content-Range"] for c in calls[1:]] == ["bytes 0-3/10", "bytes 4-7/10", "bytes 8-9/10"]
    assert json.loads(calls[0][2])["parents"] == ["pasta"]


def test_sem_credencial_explica_o_que_fazer(monkeypatch, tmp_path):
    monkeypatch.delenv("DRIVE_OAUTH_JSON", raising=False)
    monkeypatch.setattr(drive, "CRED", tmp_path / "nada.json")
    with pytest.raises(drive.DriveError, match="drive.py login"):
        drive.load_cred()
