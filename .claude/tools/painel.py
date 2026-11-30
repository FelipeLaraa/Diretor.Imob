#!/usr/bin/env python3
"""Painel do estudio: quem esta com cada video.

Uso (dentro do WSL):
  painel.py set <job> --etapa N [--espera G1|G2|G4] [--emp NOME] [--modo premium|corretor]
                      [--final CAMINHO] [--nota TEXTO] [--com QUEM]
  painel.py done <job> [--final CAMINHO]
  painel.py task <id> --quem "Lucão|Ian" --oque "o que esta fazendo" [--espera "o que falta do Felipe"] [--feito] [--remover]
  painel.py build

Outros trabalhos (kits, roteiros): ~/Downloads/editonny/_painel/tarefas.json
Estado de cada video: ~/Downloads/editonny/<job>/status.json
Saida: painel.html na raiz da pasta do estudio (2 niveis acima deste script).
"""
import argparse
import datetime
import html
import json
import pathlib

JOBS = pathlib.Path.home() / "Downloads" / "editonny"
OUT = pathlib.Path(__file__).resolve().parents[2] / "painel.html"

STEPS = [
    (1, "Transcrição", "Transcritor"),
    (2, "Direção", "Nicole"),
    (3, "Corte", "Nicole"),
    (4, "Efeitos e mockup", "Nicole + Criativo"),
    (5, "Recorte", "Editora de execução"),
    (6, "Render base", "Editora de execução"),
    (7, "Montagem", "Editora de execução"),
    (8, "Conferir frames", "Nicole"),
    (9, "Entrega", "Editora de execução"),
]
GATES = {
    "G1": "aprovar a direção (o que corta e o que fica)",
    "G2": "aprovar os efeitos e o texto dos cards",
    "G4": "publicar ou enviar (só você faz)",
}
TEAM_CHAT = [
    ("Nicole", "Edita e entrega os vídeos. Você pede com /editar."),
    ("Lucão", "Vende: cria o kit e define as mídias do corretor."),
    ("Ian", "Roteirista e diretor do passo a passo pro corretor."),
    ("Brainstorm", "Ideias novas e testes."),
]
TEAM_AUTO = [
    ("Transcritor", "Transcreve o vídeo bruto e marca as melhores frases."),
    ("Diretor de arte", "Fontes, tipografia e cores, da empresa e de cada projeto."),
    ("Criativo", "Propõe ganchos e um efeito por fala."),
    ("Editora de execução", "Recorte, render, montagem, conferência e arquivo final."),
]


def now():
    return datetime.datetime.now().strftime("%d/%m %H:%M")


def load(job):
    p = JOBS / job / "status.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"job": job}


def save(job, st):
    d = JOBS / job
    d.mkdir(parents=True, exist_ok=True)
    st["atualizado"] = now()
    (d / "status.json").write_text(json.dumps(st, ensure_ascii=False, indent=2), encoding="utf-8")


def e(x):
    return html.escape(str(x or ""))


def job_card(st):
    etapa = int(st.get("etapa", 0))
    done = st.get("entregue", False)
    name = dict((n, t) for n, t, _ in STEPS).get(etapa, "—")
    who = st.get("com") or dict((n, w) for n, _, w in STEPS).get(etapa, "—")
    espera = st.get("espera") or ""
    dots = "".join(
        '<i class="{}" title="{}. {}"></i>'.format(
            "ok" if (done or n < etapa) else ("now" if n == etapa else ""), n, e(t)
        )
        for n, t, _ in STEPS
    )
    if done:
        state = '<span class="tag fim">Entregue</span>'
        line = "Arquivo final pronto. Publicar ou enviar é com você."
    elif espera:
        state = '<span class="tag you">Esperando você</span>'
        line = "Falta você {}.".format(e(GATES.get(espera, espera)))
    else:
        state = '<span class="tag run">Em andamento</span>'
        line = "Está com: <b>{}</b>.".format(e(who))
    extra = ""
    if st.get("final"):
        extra += '<div class="sm">Arquivo: {}</div>'.format(e(st["final"]))
    if st.get("nota"):
        extra += '<div class="sm">Nota: {}</div>'.format(e(st["nota"]))
    return (
        '<div class="job"><div class="top"><div><b>{emp}</b> <span class="sm">{modo} · {job}</span></div>{state}</div>'
        '<div class="dots">{dots}</div>'
        '<div class="step">Etapa {n} de 9: <b>{name}</b></div><div>{line}</div>{extra}'
        '<div class="sm">Atualizado {upd}</div></div>'
    ).format(
        emp=e(st.get("emp") or st.get("job")), modo=e(st.get("modo", "")), job=e(st.get("job")),
        state=state, dots=dots, n=9 if done else etapa, name="Entrega" if done else e(name),
        line=line, extra=extra, upd=e(st.get("atualizado", "")),
    )


TASKS = JOBS / "_painel" / "tarefas.json"


def load_tasks():
    if TASKS.exists():
        try:
            return json.loads(TASKS.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_tasks(t):
    TASKS.parent.mkdir(parents=True, exist_ok=True)
    TASKS.write_text(json.dumps(t, ensure_ascii=False, indent=2), encoding="utf-8")


def task_card(tid, t):
    if t.get("feito"):
        state = '<span class="tag fim">Feito</span>'
        line = "Concluído."
    elif t.get("espera"):
        state = '<span class="tag you">Esperando você</span>'
        line = "Falta você: {}.".format(e(t["espera"]))
    else:
        state = '<span class="tag run">Em andamento</span>'
        line = "Está com: <b>{}</b>.".format(e(t.get("quem")))
    return (
        '<div class="job"><div class="top"><div><b>{quem}</b> <span class="sm">{tid}</span></div>{state}</div>'
        '<div class="step">{oque}</div><div>{line}</div><div class="sm">Atualizado {upd}</div></div>'
    ).format(quem=e(t.get("quem")), tid=e(tid), state=state, oque=e(t.get("oque")), line=line, upd=e(t.get("atualizado")))


def build():
    tasks = load_tasks()
    order = lambda kv: (0 if kv[1].get("espera") and not kv[1].get("feito") else (2 if kv[1].get("feito") else 1), kv[0])
    tasks_html = "".join(task_card(k, v) for k, v in sorted(tasks.items(), key=order)) or (
        '<p class="sm">Nada registrado. Lucão e Ian registram aqui o que estão fazendo.</p>'
    )
    sts = []
    if JOBS.exists():
        for p in JOBS.glob("*/status.json"):
            try:
                sts.append(json.loads(p.read_text(encoding="utf-8")))
            except Exception:
                pass
    key = lambda s: (0 if s.get("espera") and not s.get("entregue") else (2 if s.get("entregue") else 1), s.get("job", ""))
    sts.sort(key=key)
    jobs = "".join(job_card(s) for s in sts) or '<p class="sm">Nenhum vídeo em andamento. Peça um para a Nicole com /editar.</p>'
    team = lambda rows: "".join('<div class="p"><b>{}</b><span>{}</span></div>'.format(e(a), e(b)) for a, b in rows)
    steps = "".join("<tr><td>{}</td><td>{}</td><td>{}</td></tr>".format(n, e(t), e(w)) for n, t, w in STEPS)
    page = PAGE.format(jobs=jobs, tasks=tasks_html, chat=team(TEAM_CHAT), auto=team(TEAM_AUTO), steps=steps, now=now())
    OUT.write_text(page, encoding="utf-8")
    print("painel:", OUT, "| videos:", len(sts), "| outros trabalhos:", len(tasks))


PAGE = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="30"><title>Painel do estúdio</title>
<style>
:root{{--bg:#fbfaf7;--fg:#1c1c1a;--mut:#6b6a65;--line:#d9d6cc;--card:#fff;--you:#b3261e;--youbg:#fdecea;--run:#0f6e56;--runbg:#e1f5ee;--fim:#5f5e5a;--fimbg:#efede6;--now:#e85d1a}}
@media (prefers-color-scheme:dark){{:root{{--bg:#161614;--fg:#eceae4;--mut:#a3a199;--line:#3a3935;--card:#1f1f1c;--you:#ffb4ab;--youbg:#4a1512;--run:#7fd9bd;--runbg:#0c3a2e;--fim:#c9c7be;--fimbg:#2c2c29;--now:#ff8a4c}}}}
*{{box-sizing:border-box}}
body{{margin:0;padding:24px 16px 48px;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif}}
.wrap{{max-width:880px;margin:0 auto}}
h1{{font-size:22px;font-weight:600;margin:0}}
h2{{font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin:32px 0 10px}}
.sm{{color:var(--mut);font-size:13px}}
.job{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:10px 0}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap}}
.tag{{font-size:12px;font-weight:600;padding:3px 10px;border-radius:999px;white-space:nowrap}}
.you{{color:var(--you);background:var(--youbg)}}.run{{color:var(--run);background:var(--runbg)}}.fim{{color:var(--fim);background:var(--fimbg)}}
.dots{{display:flex;gap:4px;margin:12px 0 8px}}
.dots i{{flex:1;height:8px;border-radius:4px;background:var(--line)}}
.dots i.ok{{background:var(--run)}}.dots i.now{{background:var(--now)}}
.step{{font-size:16px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px}}
.p{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}}
.p b{{display:block}}.p span{{font-size:13px;color:var(--mut)}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:14px}}
td,th{{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left}}th{{color:var(--mut);font-weight:600;font-size:12px}}
</style></head><body><div class="wrap">
<h1>Painel do estúdio</h1><div class="sm">Atualizado {now}. A página recarrega sozinha a cada 30 segundos.</div>
<h2>Vídeos (Nicole)</h2>{jobs}
<h2>Kits e roteiros (Lucão e Ian)</h2>{tasks}
<h2>Com quem você fala</h2><div class="grid">{chat}</div>
<h2>Quem roda sozinho (a Nicole chama)</h2><div class="grid">{auto}</div>
<h2>As 9 etapas</h2><div class="scroll"><table><tr><th>#</th><th>Etapa</th><th>Quem faz</th></tr>{steps}</table></div>
</div></body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("set")
    s.add_argument("job")
    s.add_argument("--etapa", type=int, required=True)
    s.add_argument("--espera", default="")
    s.add_argument("--emp")
    s.add_argument("--modo")
    s.add_argument("--final")
    s.add_argument("--nota")
    s.add_argument("--com")
    d = sub.add_parser("done")
    d.add_argument("job")
    d.add_argument("--final")
    t = sub.add_parser("task")
    t.add_argument("id")
    t.add_argument("--quem")
    t.add_argument("--oque")
    t.add_argument("--espera", default=None)
    t.add_argument("--feito", action="store_true")
    t.add_argument("--remover", action="store_true")
    sub.add_parser("build")
    a = ap.parse_args()
    if a.cmd == "task":
        tasks = load_tasks()
        if a.remover:
            tasks.pop(a.id, None)
        else:
            cur = tasks.get(a.id, {})
            if a.quem:
                cur["quem"] = a.quem
            if a.oque:
                cur["oque"] = a.oque
            cur["espera"] = a.espera or ""
            cur["feito"] = bool(a.feito)
            cur["atualizado"] = now()
            tasks[a.id] = cur
        save_tasks(tasks)
    elif a.cmd == "set":
        st = load(a.job)
        st.update(job=a.job, etapa=a.etapa, espera=a.espera, entregue=False, com=a.com or "")
        for k in ("emp", "modo", "final", "nota"):
            if getattr(a, k):
                st[k] = getattr(a, k)
        save(a.job, st)
    elif a.cmd == "done":
        st = load(a.job)
        st.update(job=a.job, etapa=9, espera="", entregue=True)
        if a.final:
            st["final"] = a.final
        save(a.job, st)
    build()


if __name__ == "__main__":
    main()
