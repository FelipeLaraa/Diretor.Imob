import json
V = json.load(open("vtimes.json")); S = V["starts"]
W = json.load(open("words.json"))
D = round(V["voice_end"] + 2.85, 2)
w = lambda f, i: W[f-1][i]["s"]
A = {"S": S, "D": D, "cta": S[13], "WD": W}
C = {
1: [("O MESMO<br>DINHEIRO,", "DINHEIRO,", 0), ("HOJE E DAQUI<br>DOIS ANOS.", "ANOS.", 3), ("OLHA A<br>DIFERENÇA.", "DIFERENÇA.", 8)],
2: [("HOJE:", "HOJE:", 0), ("OITOCENTOS<br>REAIS", "OITOCENTOS", 1), ("POR MÊS.", "MÊS.", 3)],
3: [("CAMINHO UM:", "UM:", 0), ("VAI PRO ROLÊ.", "ROLÊ.", 2)],
4: [("VAI PRO<br>DELIVERY.", "DELIVERY.", 0)],
5: [("VAI PRA<br>AQUELA COMPRA", "COMPRA", 0), ("QUE VOCÊ<br>NEM LEMBRA.", "LEMBRA.", 4)],
6: [("DOIS ANOS<br>DEPOIS,", "DEPOIS,", 0), ("SUMIU.", "SUMIU.", 3), ("NÃO SOBROU<br>NADA.", "NADA.", 4)],
7: [("E VOCÊ<br>CONTINUA", "CONTINUA", 0), ("NO ALUGUEL,", "ALUGUEL,", 3), ("DO MESMO<br>JEITO.", "JEITO.", 5)],
8: [("CAMINHO DOIS:", "DOIS:", 0), ("OS MESMOS<br>OITOCENTOS REAIS", "OITOCENTOS", 2), ("VÃO PRA<br>ENTRADA", "ENTRADA", 6), ("DO SEU APÊ.", "APÊ.", 9)],
9: [("MÊS A MÊS,", "MÊS,", 0), ("A OBRA SOBE", "OBRA", 3), ("JUNTO COM<br>VOCÊ.", "VOCÊ.", 6)],
10: [("VOCÊ ADQUIRE", "ADQUIRE", 0), ("PATRIMÔNIO.", "PATRIMÔNIO.", 2)],
11: [("UMA COISA<br>QUE É SUA,", "SUA,", 0), ("COM O SEU<br>NOME.", "NOME.", 5)],
12: [("NA CHAVE,", "CHAVE,", 0), ("O ALUGUEL<br>PODE SUMIR", "SUMIR", 2), ("E O APÊ<br>É SEU.", "SEU.", 6)],
13: [("E FECHANDO", "FECHANDO", 0), ("ATÉ O NATAL,", "NATAL,", 2), ("TEM CONDIÇÕES<br>ESPECIAIS.", "ESPECIAIS.", 5)],
}
LEG = []
for L, ch in C.items():
    ws = W[L-1]
    for k, (txt, kw, i0) in enumerate(ch):
        t0 = ws[i0]["s"]
        t1 = ws[ch[k+1][2]]["s"] if k+1 < len(ch) else ws[-1]["e"] + 0.2
        LEG.append([round(t0, 2), round(t1, 2), txt, kw])
A["LEG"] = LEG
E = lambda n, t: [n, round(t, 2)]
EV = [E("fast-whoosh", 0.2), E("tick", 0.7),
 E("pop", 3.25), E("tick", w(2,0)+0.12), E("pop", w(2,1)),
 E("fast-whoosh", 5.45), E("pop", w(3,4)), E("fast-whoosh", 6.7), E("pop", w(4,2)), E("fast-whoosh", 7.75), E("pop", w(5,3)), E("pop", w(5,6)),
 E("fast-whoosh", w(6,0)), E("tick", w(6,1)), E("pop", w(6,3)), E("tick", w(6,4)),
 E("dull-thud", w(7,4)), E("tick", w(7,6)),
 E("fast-whoosh", 14.5), E("pop", w(8,4)), E("pop", w(8,8)),
 E("tick", w(9,0)), E("tick", w(9,2)), E("tick", w(9,4)), E("tick", w(9,5)), E("tick", w(9,6)),
 E("pop", w(10,0)), E("pop", w(10,2)),
 E("fast-whoosh", w(11,3)), E("dull-thud", w(11,5)),
 E("pop", w(12,1)), E("tick", w(12,3)), E("dull-thud", 25.12), E("notification-ding", w(12,6)+0.25),
 E("pop", w(13,2)), E("dull-thud", w(13,2)+0.2), E("pop", w(13,6)),
 E("fast-whoosh", 28.55), E("pop", 29.05), E("pop", 29.25), E("pop", 29.45), E("notification-ding", 29.72)]
for t in (29.95, 30.4, 30.85, 31.2, 31.45, 31.65): EV.append(E("pop", t))
A["EV"] = EV
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print(D, A["cta"], len(LEG))
