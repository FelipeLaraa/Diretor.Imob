
import json
V=json.load(open("vtimes.json"));S=V["starts"];DU=V["durs"]
W=json.load(open("words.json"))
D=round(V["voice_end"]+2.6,2)
import unicodedata,re
def nrm(s): return re.sub(r"[^a-z0-9$]","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
def wt(f,txt,occ=0,key="s",exact=False):
    n=0
    for w in W[f-1]:
        if (nrm(w["w"])==nrm(txt)) if exact else nrm(w["w"]).startswith(nrm(txt)):
            if n==occ: return w[key]
            n+=1
    raise Exception(f"nf {f} {txt}")
C={
1:[("VOCÊ ACHA QUE","ACHA","você",0),("PRECISA JUNTAR MUITO","MUITO","precisa",0),("PRA COMPRAR UM APÊ?","APÊ?","pra",0)],
2:[("TIPO VINTE, TRINTA MIL","MIL","tipo",0),("GUARDADOS ANTES DE COMEÇAR?","GUARDADOS","guardados",0)],
3:[("MUITA GENTE PENSA ASSIM.","ASSIM.","muita",0),("E PASSA ANOS ESPERANDO.","ANOS","e",0)],
4:[("GUARDANDO,","GUARDANDO,","guardando",0),("CORTANDO TUDO,","TUDO,","cortando",0),("DIZENDO NÃO PRA TUDO.","NÃO","dizendo",0)],
5:[("E ENQUANTO ISSO,","ISSO,","enquanto",0),("O ALUGUEL SAI TODO MÊS.","ALUGUEL","o",0)],
6:[("O COFRE ENCHE DEVAGAR.","DEVAGAR.","o",0),("O ALUGUEL SAI RÁPIDO.","RÁPIDO.","o",1)],
7:[("SÓ QUE ISSO É MITO.","MITO.","só",0)],
8:[("NA PLANTA,","PLANTA,","na",0),("A ENTRADA É PARCELADA.","PARCELADA.","a",0)],
9:[("VOCÊ COMEÇA","COMEÇA","você",0),("COM OITOCENTOS REAIS.","OITOCENTOS","com",0)],
10:[("E VAI PAGANDO","PAGANDO","e",0),("ENQUANTO A OBRA SOBE.","OBRA","enquanto",0)],
11:[("QUANDO A OBRA FICA PRONTA,","PRONTA,","quando",0),("VOCÊ PEGA A CHAVE.","CHAVE.","você",0)],
12:[("SEM PRECISAR ESPERAR","ESPERAR","sem",0),("TER TUDO GUARDADO.","GUARDADO.","ter",0)],
13:[("VOCÊ COMEÇA PEQUENO","PEQUENO","você",0),("E CHEGA NA CHAVE.","CHAVE.","e",0)],
}
LEG=[]
for f,ch in C.items():
    ws=W[f-1]; end=S[f-1]+DU[f-1]+0.15
    st=[wt(f,c[2],c[3],exact=True) for c in ch]
    st[0]=S[f-1]
    for k,(txt,kw,_,_) in enumerate(ch):
        t1=st[k+1] if k+1<len(ch) else end
        LEG.append([round(st[k],2),round(t1,2),txt,kw])
A={"S":S,"DU":DU,"D":D,"cta":S[13],"WD":W,"LEG":LEG}
F=lambda n:S[n-1]
E=lambda n,t:[n,round(t,2)]
EV=[E("fast-whoosh",0.2),E("pop",0.3)]
EV+=[E("tick",wt(2,"20")),E("pop",wt(2,"30"))]
EV+=[E("fast-whoosh",5.4)]+[E("pop",F(3)+.15+i*.45) for i in range(3)]+[E("tick",F(3)+.9+i*.55) for i in range(3)]
EV+=[E("tick",F(4)+.25+i*.5+.4) for i in range(5)]
EV+=[E("pop",F(5)+.05),E("fast-whoosh",F(5)+.6)]+[E("tick",F(5)+.7+i*.55) for i in range(3)]
EV+=[E("tick",F(6)+.12+i*.3) for i in range(8)]
EV+=[E("dull-thud",wt(7,"mito")),E("pop",wt(7,"mito")+.55)]
EV+=[E("fast-whoosh",F(8)+.1)]+[E("tick",F(8)+.2+i*.34) for i in range(5)]
EV+=[E("fast-whoosh",F(9)+.05),E("pop",wt(9,"oitocentos"))]
EV+=[E("fast-whoosh",F(10)-.1),E("dull-thud",F(10)+.45)]+[E("tick",F(10)+.5+i*.3) for i in range(5)]
EV+=[E("pop",F(11)+.1),E("notification-ding",wt(11,"chave")+.05)]
EV+=[E("pop",F(12)+.1),E("tick",F(12)+.3),E("pop",wt(12,"esperar"))]
EV+=[E("tick",F(13)+.3+i*.26) for i in range(5)]+[E("notification-ding",wt(13,"chave")+.05)]
T=F(14)
EV+=[E("fast-whoosh",T-.6),E("pop",T+.02)]+[E("pop",T+x) for x in (.5,.95,1.4,1.8,2.1,2.35)]
A["EV"]=EV
json.dump(A,open("anchors.json","w"),ensure_ascii=False)
print(D,len(LEG),len(EV))
for l in LEG: print(l)
