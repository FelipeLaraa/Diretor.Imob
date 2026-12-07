#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
cd "$P" || exit 1
python3 - "$P/project.json" <<'PY'
import json, sys
p=sys.argv[1]; d=json.load(open(p))
d["animations"]=[a for a in d["animations"] if a.get("id")!="a_ilustr"]
json.dump(d,open(p,"w"),ensure_ascii=False,indent=2)
print("animations:",len(d["animations"]),"| a_ilustr removido")
PY
python3 build.py compose 2>&1 | tail -2
python3 build.py hf render --quality draft --output renders/cards_v8.mp4 2>&1 | tail -5
ls -la "$P/renders/cards_v8.mp4"
echo "FIM-v8"
