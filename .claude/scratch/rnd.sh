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
