cd ~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project
python3 - <<'PY'
import json
d=json.load(open('project.json'))
for a in d['animations']: print(a.get('start'),a.get('end'),a.get('type') or a.get('piece'),a.get('where'), str(a)[:140])
w=json.load(open('../edit/captions.json'))
s=json.dumps(w,ensure_ascii=False)
PY
python3 -c "
import json;c=json.load(open('../edit/captions.json'))
for k in c:
  v=c[k]
  if isinstance(v,list) and v and isinstance(v[0],dict): 
    for x in v:
      t=x.get('start',0)
      if 19<t<33: print(k,x.get('start'),x.get('text'))
"
ls ../../ ; ls renders
