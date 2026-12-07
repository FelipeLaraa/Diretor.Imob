#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
E="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
cd "$P" || exit 1

echo "=== checa sintaxe dos build.py patchados ==="
python3 -m py_compile "$E/project-template/build.py" && echo "template OK" || { echo "TEMPLATE QUEBROU"; exit 1; }
python3 -m py_compile "$P/build.py" && echo "job OK" || { echo "JOB QUEBROU"; exit 1; }

echo "=== seta style=dinamico no project.json ==="
python3 - "$P/project.json" <<'PY'
import json,sys
p=sys.argv[1]; d=json.load(open(p)); d["style"]="dinamico"
json.dump(d,open(p,"w"),ensure_ascii=False,indent=2); print("style:",d["style"])
PY

echo "=== compose + render v9 ==="
python3 build.py compose 2>&1 | tail -3
python3 build.py hf render --quality draft --output renders/cards_v9.mp4 2>&1 | tail -6
ls -la "$P/renders/cards_v9.mp4" 2>&1
echo "FIM-v9"
