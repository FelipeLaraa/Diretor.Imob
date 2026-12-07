#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
cd "$P" || exit 1

echo "### edita animations: todos where=top + card emergencia"
python3 - "$P/project.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
for a in d["animations"]:
    a["where"] = "top"
# card de emergencia (estilo contador) na "taxa vai aumentar" (~44.6s)
d["animations"].append({
    "type":"counter","id":"a_urgencia","at":44.6,"exit":46.9,
    "finalValue":46,"suffix":" dias","label":"só até 20/12","duration":1.0,"where":"top"
})
json.dump(d, open(p,"w"), ensure_ascii=False, indent=2)
print("animations:", len(d["animations"]), "| todos where=top + urgencia")
PY

echo "### compose + render"
python3 build.py compose 2>&1 | tail -4
echo "compose exit: ${PIPESTATUS[0]}"
python3 build.py hf render --quality draft --output renders/cards_v4.mp4 2>&1 | tail -6
ls -la "$P/renders/cards_v4.mp4" 2>&1
echo "===== FIM ====="
