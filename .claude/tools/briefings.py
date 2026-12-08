#!/usr/bin/env python3
"""Leitor do loop Muse <-> Claude: briefings pendentes e recados nao integrados.

Uso (na raiz do repo, Windows/WSL/nuvem, so stdlib):
  python3 .claude/tools/briefings.py          # o que a Nicole precisa fazer agora
  python3 .claude/tools/briefings.py --todos  # todos os briefings com status

Le cerebro/briefings/AAAA-MM-DD-*.md e cerebro/recados-muse/AAAA-MM-DD-*.md
(front matter simples `chave: valor`). Formato: cerebro/briefings/LEIA-ME.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
BRIEFINGS = ROOT / "cerebro" / "briefings"
RECADOS = ROOT / "cerebro" / "recados-muse"
NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-.+\.md$")


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    meta = {}
    for line in text[3:end].splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            meta[key.strip().lower()] = value.strip()
    return meta


def files(folder):
    return sorted(p for p in folder.glob("*.md") if NAME.match(p.name)) if folder.is_dir() else []


def main():
    todos = "--todos" in sys.argv
    pend, sem_cab = [], []
    print("BRIEFINGS (cerebro/briefings/)")
    for p in files(BRIEFINGS):
        meta = front_matter(p)
        if meta is None or "status" not in meta:
            sem_cab.append(p.name)
            continue
        status = meta["status"].lower()
        if status == "pendente":
            pend.append((p.name, meta))
        if todos:
            print(f"  [{status}] {p.name}  formato={meta.get('formato', '?')}  job={meta.get('job') or '-'}")
    if not todos:
        for name, meta in pend:
            print(f"  PENDENTE {name}  formato={meta.get('formato', '?')}")
        if not pend:
            print("  nenhum pendente")
    for name in sem_cab:
        print(f"  AVISO sem cabeçalho de status (não aciono): {name}")

    print("RECADOS DO MUSE (cerebro/recados-muse/)")
    abertos = 0
    for p in files(RECADOS):
        meta = front_matter(p) or {}
        integ = meta.get("integrado", "não").lower()
        if integ in ("sim", "s", "yes") and not todos:
            continue
        abertos += 1
        print(f"  [{meta.get('veredito', '?')}] {p.name}  briefing={meta.get('briefing', '?')}  integrado={integ}")
    if not abertos:
        print("  nenhum recado pra integrar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
