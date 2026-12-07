import json,os,re
J=os.path.expanduser("~/Downloads/editonny/2026-11-09-atmosfera-jaguare-rapido")
OUT="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/transcricoes-atmosfera"
os.makedirs(OUT,exist_ok=True)
KEY=re.compile(r"(?i)\b(\d+|um|dois|três|tres|quatro|cinco|seis|nove|doze|trinta|cury|atmosfera|usp|unip|villa|lobos|parque|beliche|varanda|brinquedoteca|academia|piscina|pet|entrada|parcela|aluguel|juros?|renda|comenta|natal|novembro|troca|soma)\b")
for n in ["3-ERROS","SURPRESAS","UM-DIA"]:
    d=json.load(open(f"{J}/{n}/transcripts/audio.json"));w=d["words"]
    segs=[];cur=[]
    for i,x in enumerate(w):
        cur.append(x)
        gap=(w[i+1]["start"]-x["end"]) if i+1<len(w) else 9
        if re.search(r"[.?!]$",x["text"]) or gap>0.6:
            segs.append((cur,gap));cur=[]
    if cur: segs.append((cur,0))
    L=[f"# {n} — transcrição marcada (Whisper large-v3-turbo, pt, {d['duration']:.1f}s)\n","Negrito = pode virar card · ~~riscado~~ = sugestão de corte (repetição/frase refeita) · [pausa Xs] = silêncio >0.6s\n"]
    texts=[" ".join(t["text"] for t in s).strip() for s,_ in segs]
    norm=lambda t:re.sub(r"\W+"," ",t.lower()).strip()
    for k,((s,gap),t) in enumerate(zip(segs,texts)):
        # repeat: a later phrase starts with the same first 3 words -> this one is a retake
        a=norm(t).split()[:3]
        retake=any(norm(t2).split()[:3]==a for t2 in texts[k+1:k+4]) and len(a)==3
        t2=KEY.sub(lambda m:f"**{m.group(0)}**",t)
        line=f"- `{s[0]['start']:6.2f}–{s[-1]['end']:6.2f}` " + (f"~~{t}~~ (refeita adiante)" if retake else t2)
        low=[x["text"] for x in s if x.get("prob",1)<0.6]
        if low: line+=f"  ⚠ baixa confiança: {', '.join(low)}"
        L.append(line)
        if gap>0.6 and gap<9: L.append(f"  [pausa {gap:.1f}s]")
    open(f"{OUT}/{n}.md","w").write("\n".join(L)+"\n")
    print(n,len(segs),d["duration"])
