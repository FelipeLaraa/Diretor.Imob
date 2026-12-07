import json,os,re
J=os.path.expanduser("~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor")
d=json.load(open(J+"/edit/transcripts/voz.json"))
fix={"3":"três","6":"seis","1":"um","2":"dois","AP":"apê","Estação":"estação","e":"e"}
out=[]
for i,x in enumerate(d["words"]):
    t=x["text"]; core=t.rstrip(",.?")
    if core in fix: t=fix[core]+t[len(core):]
    out.append({"w":t,"s":round(x["start"],2),"e":round(x["end"],2)})
m=[]
for o in out:
    if m and m[-1]["w"]=="Palmeiras" and o["w"]=="Barra":
        m[-1]["w"]="Palmeiras-Barra"; m[-1]["e"]=o["e"]; continue
    m.append(o)
out=m
# fala 1 'e' minusc -> 'E' inicio de fala 6
for o in out:
    if o["s"]==27.66: o["w"]="E"
    if o["w"].startswith("Perdizes") and o["s"]>37: o["w"]="PERDIZES"
json.dump(out,open(J+"/edit/words.json","w"),ensure_ascii=False,indent=0)
starts=[0.0,7.14,10.71,16.36,21.37,27.66,30.61,35.52,37.78]
bold=re.compile(r"^(três|seis|um|dois|Barra|Funda|Parque|Perdizes|Cury|Palmeiras-Barra|PERDIZES|Água|Branca|beach|tennis|pet|place|metrô|aluguel|apê|Comenta|simulação|piscina|sauna|academia|churrasqueira|terraço|suíte|chave|soma|abrir)\b",re.I)
L=["# Transcrição marcada — parque-das-perdizes-corretor","","Fonte: voz IA (edge-tts Antonio), 43,7 s, pt. Texto corrigido pelo roteiro. **negrito** = nome/número/dor/CTA. Sem trechos riscados (voz IA, sem gagueira).","",]
for n,s in enumerate(starts):
    e=starts[n+1] if n<8 else 99
    ws=[o for o in out if s<=o["s"]<e]
    txt=" ".join(("**%s**"%o["w"] if bold.match(o["w"]) else o["w"]) for o in ws).replace("** **"," ")
    L.append("- [%05.2f - %05.2f] F%d: %s"%(ws[0]["s"],ws[-1]["e"],n+1,txt))
open(J+"/transcricao-marcada.md","w").write("\n".join(L)+"\n")
print(open(J+"/transcricao-marcada.md").read())
