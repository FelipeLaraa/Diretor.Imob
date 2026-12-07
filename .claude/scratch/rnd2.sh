J="$HOME/Downloads/editonny/2026-11-05-teste-rapido"
python3 - <<"PY"
import json,os
J=os.path.expanduser("~/Downloads/editonny/2026-11-05-teste-rapido/edit")
S=[(0.0,1.35),(6.0,7.35),(8.75,9.95),(11.75,12.65),(13.05,14.75),(16.05,19.45),(20.05,24.95),(25.65,27.05),(29.75,34.75),(35.45,37.75)]
o=0;seg=[]
for i,(a,b) in enumerate(S):
    seg.append(dict(id=f"r{i+1:03d}",source="raw",src_start=a,src_end=b,out_start=round(o,3),out_end=round(o+b-a,3))); o+=b-a
json.dump(dict(fps=30.0,fps_str="30",width=1080,height=1920,duration=23.6,frames=708,video="cut.mp4",segments=seg),open(J+"/cut_timeline.json","w"),indent=1)
PY
J="$HOME/Downloads/editonny/2026-11-05-teste-rapido/project"; cd $J
python3 - <<'PY'
import json
cury=json.load(open('/home/felipe/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/project.json'))
d=json.load(open('project.json'))
d['title']='Teste imovel na planta'; d['captions']=cury.get('captions',d['captions'])
T='top'
d['animations']=[
 {"type":"label","id":"c1","at":0.1,"exit":1.4,"text":"Imóvel *na planta*","where":T},
 {"type":"counter","id":"c2","at":1.5,"exit":2.6,"finalValue":300000,"prefix":"R$ ","label":"valor do imóvel","duration":0.8,"where":T},
 {"type":"label","id":"c3","at":2.7,"exit":5.1,"text":"Entrada: *R$ 10 mil*","where":T},
 {"type":"checklist","id":"c4","at":5.3,"exit":14.6,"title":"Em *3 anos* até a entrega","items":[{"text":"Só 30% do imóvel","at":7.1},{"text":"R$ 100 mil","at":9.3},{"text":"R$ 1.250/mês","at":11.9}],"where":T},
 {"type":"counter","id":"c5","at":18.6,"exit":21.0,"finalValue":500000,"prefix":"R$ ","label":"vale na entrega","duration":1.0,"where":T},
 {"type":"label","id":"c6","at":21.2,"exit":23.5,"text":"Ou *financia* e quita","where":T}]
json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)
print(d['captions'])
PY
python3 build.py compose 2>&1 | grep -iE "error|warn|ok" | head -8
SECONDS=0
python3 build.py hf render --quality standard --output renders/teste_v1.mp4 2>&1 | grep -iE "error|ok:" | grep -v numpy | tail -3
echo "render=${SECONDS}s"; ls -la renders/teste_v1.mp4
