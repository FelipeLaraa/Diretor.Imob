#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
E="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
ST="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/edit/state.json"
cd "$P" || exit 1

echo "=== re-confirma settingsHash (style=dinamico, aprovado pelo Felipe) ==="
PYTHONPATH="$E/helpers" uv run --directory "$E" python - "$P/project.json" "$ST" <<'PY'
import sys, json
import project_contract as pc
cfg = json.load(open(sys.argv[1], encoding='utf-8'))
new = pc.settings_hash(cfg)
st = json.load(open(sys.argv[2], encoding='utf-8'))
hits = 0
def walk(o):
    global hits
    if isinstance(o, dict):
        if o.get('approved') is True and 'settingsHash' in o:
            print('conf antigo:', o['settingsHash'], '-> novo:', new); o['settingsHash']=new; hits+=1
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(st)
json.dump(st, open(sys.argv[2],'w',encoding='utf-8'), ensure_ascii=False, indent=2)
print('confirmacoes atualizadas:', hits)
PY

echo "=== compose + render v9 ==="
python3 build.py compose 2>&1 | tail -3
python3 build.py hf render --quality draft --output renders/cards_v9.mp4 2>&1 | tail -6
ls -la "$P/renders/cards_v9.mp4" 2>&1
echo "FIM-v9b"
