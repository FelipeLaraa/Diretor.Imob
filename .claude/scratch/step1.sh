J=~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002
cd $J/project
E=~/.local/share/editonny
find $E -name captions.py | head -3
python3 -c "
import json;c=json.load(open('../edit/captions.json'))
print(type(c), list(c)[:5] if isinstance(c,dict) else len(c))
s=json.dumps(c,ensure_ascii=False)
import re
for w in ['Obrigado','turno']: i=s.find(w); print(w, s[max(0,i-200):i+80] if i>=0 else None)
"
uv run --directory $E/engine python tools/person_cutout.py --help 2>&1 | tail -20 || python3 tools/person_cutout.py --help 2>&1| tail -20
