import json, unicodedata, re
V = json.load(open("vtimes.json")); S = V["starts"]; DU = V["durs"]
W = json.load(open("words.json"))
D = round(V["voice_end"] + 2.0, 2)
def nrm(s): return re.sub(r"[^a-z0-9$]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def wt(f, txt, occ=0, key="s", exact=False):
    n = 0
    for w in W[f-1]:
        if (nrm(w["w"]) == nrm(txt)) if exact else nrm(w["w"]).startswith(nrm(txt)):
            if n == occ: return w[key]
            n += 1
    raise Exception(f"nf {f} {txt}")
EX = ("de", "no", "pra", "com", "isso", "a")
C = {
1: [("VAI MUDAR A VENDA", "VENDA", None, 0), ("DE IMÓVEL NOVO.", "NOVO.", "de", 0), ("VOCÊ JÁ SABIA?", "SABIA?", "voce", 0)],
2: [("É A REFORMA", "REFORMA", None, 0), ("TRIBUTÁRIA.", "TRIBUTÁRIA.", "tributaria", 0)],
3: [("AQUELA QUE TODO MUNDO", "MUNDO", None, 0), ("COMENTA E QUASE", "COMENTA", "comenta", 0), ("NINGUÉM EXPLICA.", "EXPLICA.", "ninguem", 0)],
4: [("ELA MEXE NOS", "MEXE", None, 0), ("IMPOSTOS DO PAÍS", "IMPOSTOS", "impostos", 0), ("INTEIRO.", "INTEIRO.", "inteiro", 0)],
5: [("E O IMÓVEL", "IMÓVEL", None, 0), ("ENTRA NESSA CONTA.", "CONTA.", "entra", 0)],
6: [("QUEM TÁ PENSANDO", "PENSANDO", None, 0), ("NO PRIMEIRO APÊ", "APÊ", "no", 0), ("PRECISA SABER", "SABER", "precisa", 0), ("DISSO AGORA.", "AGORA.", "disso", 0)],
7: [("NÃO PRA FICAR COM MEDO.", "MEDO.", None, 0), ("PRA DECIDIR MELHOR.", "MELHOR.", "pra", 1)],
8: [("NA HORA DE COMPRAR,", "COMPRAR,", None, 0), ("VALE PERGUNTAR", "PERGUNTAR", "vale", 0), ("COMO A REFORMA", "REFORMA", "como", 0), ("AFETA O SEU CASO.", "CASO.", "afeta", 0)],
9: [("VALE FAZER A SIMULAÇÃO", "SIMULAÇÃO", None, 0), ("COM CALMA.", "CALMA.", "com", 0)],
10: [("PRA SABER QUANTO", "QUANTO", None, 0), ("CABE NO SEU BOLSO", "CABE", "cabe", 0), ("DE VERDADE.", "VERDADE.", "de", 0)],
11: [("E VALE CONVERSAR", "CONVERSAR", None, 0), ("COM QUEM ACOMPANHA", "ACOMPANHA", "com", 0), ("ISSO TODO DIA.", "DIA.", "isso", 0)],
12: [("QUEM ENTENDE ANTES,", "ANTES,", None, 0), ("COMPRA MELHOR.", "MELHOR.", "compra", 0)],
13: [("E COMPRA SEM SUSTO.", "SUSTO.", None, 0)],
}
LEG = []
for f, ch in C.items():
    end = S[f-1] + DU[f-1] + 0.15
    st = [S[f-1] if c[2] is None else wt(f, c[2], c[3], exact=c[2] in EX) for c in ch]
    for k, c in enumerate(ch):
        t1 = st[k+1] if k+1 < len(ch) else end
        LEG.append([round(st[k], 2), round(t1, 2), c[0], c[1]])
A = {"S": S, "DU": DU, "D": D, "cta": S[13], "WD": W, "LEG": LEG}
F = lambda n: S[n-1]
E = lambda n, t: [n, round(t, 2)]
EV = []
for n in (2, 3, 4, 6, 8, 9, 10, 11):
    EV.append(E("fast-whoosh", F(n) - .3))
EV.append(E("fast-whoosh", F(14) - .35))
EV += [E("pop", 2.2), E("pop", F(2)+.6), E("pop", F(3)+1.0), E("pop", F(3)+1.55)]
EV += [E("pop", F(4)+.6), E("pop", F(4)+.7), E("pop", F(5)+.95)]
EV += [E("tick", F(6)+.8), E("tick", F(6)+1.4)]
EV += [E("dull-thud", F(7)+1.1)]
EV += [E("pop", F(8)+1.1), E("pop", F(8)+1.45), E("tick", F(8)+2.3)]
EV += [E("tick", F(9)+.85), E("tick", F(9)+1.0), E("tick", F(9)+1.15)]
EV += [E("tick", F(10)+.85), E("tick", F(10)+1.6)]
EV += [E("pop", F(11)+.9), E("tick", F(11)+1.8)]
EV += [E("pop", F(12)+.75), E("notification-ding", F(12)+1.15)]
EV += [E("dull-thud", F(13)+.2)]
EV += [E("pop", F(14)+.02)]
EV.sort(key=lambda e: e[1])
A["EV"] = EV
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print(D, len(LEG), len(EV))
for l in LEG: print(l)
