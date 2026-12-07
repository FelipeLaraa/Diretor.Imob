import json
V=json.load(open("vtimes.json")); S=[None]+V["starts"]
W=[None]+json.load(open("words.json"))
D=round(V["voice_end"]+1.55,2)
def w(L,i): return W[L][i]["s"]
A={"S":S[1:],"D":D,"cta":S[12]}
A.update(e1=w(2,3),e2=w(2,4),e3=w(2,7),e4=w(2,8),resp=w(2,10),
 coin1=w(3,1),indo=w(3,7),err=w(3,10),
 three=w(4,1),pins=w(5,4),pill6=w(6,2),q7=w(7,3),
 junto=w(8,3),fim=w(8,7),
 sumir=w(9,3),vao=w(9,8),ent=w(9,11),
 r800=w(10,1),start=w(10,5),ent2=w(10,7),
 key=w(11,4),gast=w(11,2))
C={
1:[("JÁ GASTO MUITO","MUITO",0),("TODO MÊS.","MÊS.",3),("SERÁ QUE CABE","CABE",5),("UMA PARCELA<br>DE R$ 800?","800?",8)],
2:[("ESSA É A<br>PERGUNTA","PERGUNTA",0),("QUE EU<br>MAIS ESCUTO.","ESCUTO.",4),("E A RESPOSTA","RESPOSTA",8),("PODE TE<br>SURPREENDER.","SURPREENDER.",11)],
3:[("CABE.","CABE.",0),("O DINHEIRO<br>JÁ EXISTE.","EXISTE.",1),("ELE SÓ ESTÁ<br>INDO PRO","INDO",4),("LUGAR ERRADO.","ERRADO.",9)],
4:[("DELIVERY","DELIVERY",0),("TRÊS VEZES<br>NA SEMANA.","VEZES",1)],
5:[("CORRIDA DE<br>APLICATIVO","CORRIDA",0),("PRA TODO LADO.","LADO.",3)],
6:[("ROLÊ","ROLÊ",0),("NO FIM DE<br>SEMANA.","SEMANA.",1)],
7:[("ASSINATURA","ASSINATURA",0),("QUE VOCÊ NEM<br>LEMBRA","LEMBRA",2),("QUE ASSINOU.","ASSINOU.",5)],
8:[("SEPARADO,","SEPARADO,",0),("PARECE POUCO.","POUCO.",1),("JUNTO, CHEGA<br>FÁCIL","JUNTO,",3),("EM R$ 800.","800.",6)],
9:[("EM VEZ DE<br>SUMIR","SUMIR",0),("NO FIM DO MÊS,","MÊS,",4),("ELAS VÃO PRA","VÃO",8),("ENTRADA DO<br>SEU APÊ.","ENTRADA",11)],
10:[("COM R$ 800,","800,",0),("VOCÊ JÁ COMEÇA","COMEÇA",3),("A ENTRADA.","ENTRADA.",6)],
11:[("NÃO É GASTAR<br>MAIS.","MAIS.",0),("É GASTAR NO","GASTAR",4),("QUE FICA<br>COM VOCÊ.","VOCÊ.",7)],
}
LEG=[]
for L,ch in C.items():
    ws=W[L]
    for k,(txt,kw,i0) in enumerate(ch):
        t0=ws[i0]["s"]; t1=ws[ch[k+1][2]]["s"] if k+1<len(ch) else ws[-1]["e"]+0.25
        LEG.append([round(t0,2),round(t1,2),txt,kw])
A["LEG"]=LEG
EV=[("fast-whoosh",0.2),("pop",0.3),("pop",A["e1"]),("pop",A["e2"]),("pop",A["e3"]),("pop",A["e4"]),("pop",A["resp"]+0.15),
 ("dull-thud",S[3]),("pop",A["coin1"]),("pop",A["coin1"]+0.14),("pop",A["coin1"]+0.28),("fast-whoosh",A["indo"]),("pop",A["err"]),
 ("fast-whoosh",S[4]-0.25),("pop",S[4]),("tick",A["three"]),("tick",S[4]+1.6),
 ("pop",S[5]),("pop",A["pins"]),("tick",S[5]+1.5),
 ("pop",S[6]),("pop",A["pill6"]),("tick",S[6]+0.95),
 ("pop",S[7]),("pop",A["q7"]),("tick",S[7]+1.55),
 ("tick",S[8]+0.1),("tick",S[8]+0.4),("tick",S[8]+0.7),("tick",S[8]+1.0),("fast-whoosh",A["junto"]),("dull-thud",A["fim"]),
 ("pop",S[9]),("pop",A["sumir"]),("fast-whoosh",A["vao"]),("tick",A["vao"]+0.3),("tick",A["vao"]+0.5),("pop",A["ent"]),
 ("fast-whoosh",S[10]-0.05),("pop",A["r800"]),("dull-thud",A["start"]),("pop",A["ent2"]),("notification-ding",A["ent2"]+0.5),
 ("fast-whoosh",A["key"]-0.05),("pop",A["key"]+0.15)]
for i,d in enumerate((0,.15,.3,.45,.6)): EV.append(("pop",28.5+d))
EV.append(("fast-whoosh",A["cta"]-0.3))
A["EV"]=[(n,round(t,2)) for n,t in EV]
json.dump(A,open("anchors.json","w"),ensure_ascii=False)
print({k:v for k,v in A.items() if k not in("LEG","EV")}); print(A["LEG"])
