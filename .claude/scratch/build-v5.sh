#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
cd "$P" || exit 1

echo "### edita project.json: blocks com renders (contain) + remove polaroid planta"
python3 - "$P/project.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
d["blocks"] = [
  {"scene":"fullscreen","start":0},
  {"scene":"contain","file":"assets/fachada.jpg","start":20.9,"end":23.3},
  {"scene":"contain","file":"assets/planta.png","start":23.3,"end":26.2},
  {"scene":"contain","file":"assets/academia.jpg","start":26.2,"end":27.9},
  {"scene":"contain","file":"assets/pet.jpg","start":27.9,"end":29.3},
  {"scene":"contain","file":"assets/jardim.jpg","start":29.3,"end":30.9},
  {"scene":"fullscreen","start":30.9}
]
# remove polaroid da planta (agora e bloco); mantem o resto, todos where=top
d["animations"] = [a for a in d["animations"] if a.get("id") != "a_planta"]
for a in d["animations"]:
    a["where"] = "top"
json.dump(d, open(p,"w"), ensure_ascii=False, indent=2)
print("blocks:", len(d["blocks"]), "| animations:", len(d["animations"]))
PY

echo "### compose + render"
python3 build.py compose 2>&1 | tail -5
echo "compose exit: ${PIPESTATUS[0]}"
python3 build.py hf render --quality draft --output renders/cards_v5.mp4 2>&1 | tail -8
ls -la "$P/renders/cards_v5.mp4" 2>&1
echo "===== FIM ====="
