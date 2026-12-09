import json, unicodedata, re
V = json.load(open("vtimes.json")); S = V["starts"]; DU = V["durs"]
W = json.load(open("words.json"))
D = round(V["voice_end"] + 2.6, 2)
def nrm(s): return re.sub(r"[^a-z0-9$]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def wt(f, txt, occ=0, key="s", exact=False):
    n = 0
    for w in W[f-1]:
        if (nrm(w["w"]) == nrm(txt)) if exact else nrm(w["w"]).startswith(nrm(txt)):
            if n == occ: return w[key]
            n += 1
    raise Exception(f"nf {f} {txt}")
C = {
1: [("SEU DINHEIRO PARADO", "PARADO", "seu", 0), ("TÁ PAGANDO UM DELIVERY", "DELIVERY", "ta", 0), ("QUE VOCÊ NEM PEDIU.", "PEDIU.", "que", 0)],
2: [("PARECE ESTRANHO, NÉ?", "ESTRANHO,", "parece", 0), ("MAS É ISSO QUE", "ISSO", "mas", 0), ("A INFLAÇÃO FAZ.", "INFLAÇÃO", "a", 0)],
3: [("VOCÊ GUARDA", "GUARDA", "voce", 0), ("CEM REAIS", "CEM", "cem", 0), ("NA GAVETA.", "GAVETA.", "na", 0)],
4: [("UM ANO DEPOIS,", "ANO", "um", 0), ("ABRE A GAVETA:", "GAVETA:", "abre", 0), ("A NOTA É A MESMA.", "MESMA.", "nota", 0)],
5: [("MAS NO MERCADO,", "MERCADO,", "mas", 0), ("ELA JÁ COMPRA", "COMPRA", "ela", 0), ("MENOS.", "MENOS.", "menos", 0)],
6: [("O ARROZ, O LEITE,", "LEITE,", "o", 0), ("O GÁS.", "GÁS.", "o", 2), ("TUDO SUBIU,", "SUBIU,", "tudo", 0), ("E A NOTA FICOU PARADA.", "PARADA.", "e", 0)],
7: [("O SEU DINHEIRO", "DINHEIRO", "o", 0), ("NÃO SUMIU.", "SUMIU.", "nao", 0), ("ELE ENCOLHEU.", "ENCOLHEU.", "ele", 0)],
8: [("ENQUANTO ISSO,", "ISSO,", "enquanto", 0), ("UM APARTAMENTO", "APARTAMENTO", "um", 0), ("FAZ O CONTRÁRIO.", "CONTRÁRIO.", "faz", 0)],
9: [("ELE É TIJOLO,", "TIJOLO,", "ele", 0), ("É ENDEREÇO.", "ENDEREÇO.", "e", 1), ("É COISA QUE", "COISA", "e", 2), ("NÃO ENCOLHE.", "ENCOLHE.", "nao", 0)],
10: [("VOCÊ COMEÇA", "COMEÇA", "voce", 0), ("COM OITOCENTOS REAIS.", "OITOCENTOS", "com", 0)],
11: [("E ELE PODE", "PODE", "e", 0), ("VALORIZAR", "VALORIZAR", "valorizar", 0), ("AINDA NA OBRA.", "OBRA.", "ainda", 0)],
12: [("EM VEZ DE GUARDAR", "GUARDAR", "em", 0), ("E VER ENCOLHER,", "ENCOLHER,", "e", 0), ("VOCÊ CONSTRÓI.", "CONSTRÓI.", "voce", 0)],
13: [("QUER VER COMO ISSO", "ISSO", "quer", 0), ("CABE NO SEU BOLSO?", "BOLSO?", "cabe", 0)],
}
LEG = []
for f, ch in C.items():
    end = S[f-1] + DU[f-1] + 0.15
    st = [wt(f, c[2], c[3], exact=True) for c in ch]
    st[0] = S[f-1]
    for k, (txt, kw, _, _) in enumerate(ch):
        t1 = st[k+1] if k+1 < len(ch) else end
        LEG.append([round(st[k], 2), round(t1, 2), txt, kw])
A = {"S": S, "DU": DU, "D": D, "cta": S[13], "WD": W, "LEG": LEG}
F = lambda n: S[n-1]
E = lambda n, t: [n, round(t, 2)]
T = F(14)
EV = [E("fast-whoosh", .2), E("pop", .6)]
EV += [E("pop", wt(2, "estranho")), E("tick", wt(2, "inflacao"))]
EV += [E("fast-whoosh", F(3)+.1), E("tick", F(3)+.95)]
EV += [E("pop", F(4)+.05), E("tick", wt(4, "abre")), E("pop", wt(4, "abre")+.35)]
EV += [E("fast-whoosh", F(5)+.0), E("tick", wt(5, "compra")+.15), E("tick", wt(5, "compra")+.45)]
EV += [E("pop", wt(6, "arroz")), E("pop", wt(6, "leite")), E("pop", wt(6, "gas")), E("tick", wt(6, "parada"))]
EV += [E("dull-thud", wt(7, "encolheu"))]
EV += [E("fast-whoosh", F(8)+.15), E("pop", wt(8, "contrario")+.1)]
EV += [E("pop", wt(9, "tijolo")), E("pop", wt(9, "endereco")), E("pop", wt(9, "nao"))]
EV += [E("fast-whoosh", F(10)), E("pop", wt(10, "oitocentos")), E("pop", wt(10, "oitocentos")+.55)]
EV += [E("tick", F(11)+.55+i*.22) for i in range(5)] + [E("dull-thud", F(11)+.35)]
EV += [E("dull-thud", wt(12, "encolher")+.12), E("notification-ding", wt(12, "constroi")+.05)]
EV += [E("pop", wt(13, "cabe"))]
EV += [E("fast-whoosh", T-.6), E("pop", T+.02)] + [E("pop", T+x) for x in (.5, .95, 1.4, 1.8, 2.1, 2.35)]
A["EV"] = EV
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print(D, len(LEG), len(EV))
for l in LEG: print(l)
