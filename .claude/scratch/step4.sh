cd ~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project

python3 - <<'PY'
import json
d=json.load(open('project.json'))
drop={'a_planta','a_f1','a_f2','a_f3','a_f4','a_dif'}
d['animations']=[a for a in d['animations'] if a.get('id') not in drop]
g=lambda f,a,z:{"scene":"greenScreen","file":f"assets/{f}","start":a,"end":z}
d['blocks']=[{"scene":"fullscreen","start":0,"end":20.0},
 g('fachada.jpg',20.0,25.78), g('planta.png',25.78,27.5), g('jardim.jpg',27.5,28.55),
 g('academia.jpg',28.55,29.3), g('pet.jpg',29.3,30.6), g("jardim.jpg",30.6,32.25),
 {"scene":"fullscreen","start":32.25}]
json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)
PY
python3 build.py compose 2>&1 | tail -8
SECONDS=0
python3 build.py hf render --quality draft --output renders/premium_v10.mp4 2>&1 | grep -v -i numpy | tail -8
echo "render=${SECONDS}s"; ls -la renders/premium_v10.mp4
