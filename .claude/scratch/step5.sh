cd ~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project
python3 - <<'PY'
import json
d=json.load(open('project.json'))
for b in d['blocks']:
  if b['scene']=='greenScreen':
    b['background']=b.pop('file',b.get('background')); b['position']='center'; b['height']=0.8
json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)
PY
python3 build.py sample 18 33 2>&1 | tail -4
SECONDS=0
python3 build.py hf render --quality draft --output renders/premium_s11.mp4 2>&1 | grep -iv numpy | grep -i "error\|ok\|render" | tail -4
echo "render=${SECONDS}s"; ls -la renders/premium_s11.mp4
