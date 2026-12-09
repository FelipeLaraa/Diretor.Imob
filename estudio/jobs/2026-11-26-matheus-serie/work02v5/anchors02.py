import json
V=json.load(open("vtimes.json")); S=[None]+V["starts"]
W=[None]+json.load(open("words.json"))
D=round(V["voice_end"]+1.55,2)
def w(L,i): return W[L][i]["s"]
def e(L,i): return W[L][i]["e"]
A={"S":S[1:],"D":D,"cta":S[12]}
A.update(pensa=w(1,7), ic1=w(2,4), ic2=w(2,7), ic3=w(2,10), ic4=w(3,1), cartao=w(3,6), c780=w(3,11),
 happy=w(4,0), acabou=w(4,4), moon=w(4,6), segunda=w(5,1), phone=w(5,3), bill=w(5,7),
 v800=w(6,2), entrada=w(6,8), m1=w(7,0), b1=w(7,3), m2=w(7,4), b2=w(7,6),
 build=w(8,2), lit=w(9,2), arrow=w(9,5), val=w(9,6), pol=w(10,1), plt=w(10,5), endr=w(10,7),
 row=w(11,0), swap=w(11,6), fly=w(11,7))
A["land"]=round(A["fly"]+0.5,2)
C={
1:[("QUATRO ROLÊS","ROLÊS",0),("OU UMA PARCELA","PARCELA",2),("DE R$ 800?","800?",5),("PENSA RÁPIDO.","RÁPIDO.",7)],
2:[("OLHA O ROLÊ:","ROLÊ:",0),("UM BARZINHO<br>AQUI,","BARZINHO",3),("UM SHOW ALI,","SHOW",6),("UMA PIZZA COM<br>A GALERA.","PIZZA",9)],
3:[("QUATRO ROLÊS<br>NO MÊS,","ROLÊS",0),("E O CARTÃO<br>JÁ FECHOU","CARTÃO",4),("EM QUASE 800.","800.",9)],
4:[("FOI BOM? FOI.","BOM?",0),("MAS ACABOU","ACABOU",3),("NO DOMINGO<br>À NOITE.","DOMINGO",5)],
5:[("NA SEGUNDA,","SEGUNDA,",0),("SOBROU FOTO<br>NO CELULAR","FOTO",2),("E FATURA<br>PRA PAGAR.","FATURA",6)],
6:[("OS MESMOS 800,","800,",0),("SÓ QUE COMO<br>PARCELA","PARCELA",3),("DA ENTRADA DO<br>SEU APÊ.","ENTRADA",7)],
7:[("MÊS UM,","UM,",0),("UM TIJOLO.","TIJOLO.",2),("MÊS DOIS,","DOIS,",4),("MAIS UM.","UM.",6)],
8:[("QUANDO VOCÊ VÊ,","VÊ,",0),("O ANDAR JÁ","ANDAR",3),("ESTÁ SUBINDO.","SUBINDO.",6)],
9:[("ENQUANTO O<br>PRÉDIO SOBE,","SOBE,",0),("ELE PODE","PODE",4),("VALORIZAR.","VALORIZAR.",6)],
10:[("O ROLÊ VIRA<br>LEMBRANÇA.","LEMBRANÇA.",0),("A PARCELA VIRA<br>ENDEREÇO.","ENDEREÇO.",4)],
11:[("NÃO PRECISA<br>PARAR DE SAIR.","SAIR.",0),("É TROCAR UM","TROCAR",5),("OU DOIS ROLÊS","DOIS",8),("POR MÊS.","MÊS.",11)],
}
LEG=[]
for L,ch in C.items():
    ws=W[L]
    for k,(txt,kw,i0) in enumerate(ch):
        t0=ws[i0]["s"]; t1=ws[ch[k+1][2]]["s"] if k+1<len(ch) else ws[-1]["e"]+0.25
        LEG.append([round(t0,2),round(t1,2),txt,kw])
A["LEG"]=LEG
EV=[("fast-whoosh",0.2),("pop",0.3),("pop",0.45),("tick",A["pensa"]),
 ("pop",A["ic1"]),("pop",A["ic2"]),("pop",A["ic3"]),("pop",A["ic4"]),("tick",A["cartao"]),("tick",A["c780"]),
 ("fast-whoosh",A["acabou"]),("pop",A["moon"]),("pop",A["segunda"]),("pop",A["phone"]),("fast-whoosh",A["bill"]-0.1),
 ("fast-whoosh",S[6]+0.05),("pop",A["v800"]),("pop",A["entrada"]),
 ("dull-thud",A["b1"]+0.2),("dull-thud",A["b2"]+0.2),("fast-whoosh",A["build"]),
 ("pop",A["arrow"]),("notification-ding",A["val"]),
 ("fast-whoosh",S[10]-0.2),("pop",A["pol"]),("pop",A["plt"]),
 ("pop",A["row"]),("tick",A["swap"]),("fast-whoosh",A["fly"]),("dull-thud",A["land"])]
for d in (0,.2,.4,.55,.7,.8): EV.append(("pop",A["land"]+d+0.05))
EV.append(("fast-whoosh",A["cta"]-0.3))
A["EV"]=[(n,round(t,2)) for n,t in EV]
json.dump(A,open("anchors.json","w"),ensure_ascii=False)
print({k:v for k,v in A.items() if k not in("LEG","EV")})
