cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch
python3 - <<'PY'
p="tr-pp2.py"; s=open(p,encoding="utf-8").read()
s=s.replace('# fala 1 ','''m=[]
for o in out:
    if m and m[-1]["w"]=="Palmeiras" and o["w"]=="Barra":
        m[-1]["w"]="Palmeiras-Barra"; m[-1]["e"]=o["e"]; continue
    m.append(o)
out=m
# fala 1 ''',1)
s=s.replace('    if o["w"].startswith("Palmeiras") : o["w"]="Palmeiras-Barra"\n','')
open(p,"w",encoding="utf-8").write(s)
PY
python3 tr-pp2.py | grep F3
python3 -c "import json,os;w=json.load(open(os.path.expanduser('~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor/edit/words.json')));print(len(w),w[33:37])"
