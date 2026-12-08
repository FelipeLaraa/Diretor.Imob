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
1: [("PAGO ALUGUEL.", "ALUGUEL.", None), ("CABE A PARCELA", "PARCELA", "cabe"), ("DE OITOCENTOS TAMBÉM?", "OITOCENTOS", "de")],
2: [("ESSA DÚVIDA", "DÚVIDA", None), ("TRAVA MUITA GENTE.", "TRAVA", "trava"), ("E FAZ SENTIDO.", "SENTIDO.", "e")],
3: [("TODO MÊS O ALUGUEL", "ALUGUEL", None), ("JÁ SAI.", "SAI.", "ja"), ("COMO É QUE VAI", "COMO", "como"), ("SOBRAR PRA MAIS UMA?", "SOBRAR", "sobrar")],
4: [("MAS CABE.", "CABE.", None), ("E TEM UM DETALHE", "DETALHE", "e"), ("QUE POUCA GENTE SABE.", "SABE.", "que")],
5: [("COM OITOCENTOS REAIS,", "OITOCENTOS", None), ("VOCÊ COMEÇA A ENTRADA.", "ENTRADA.", "voce")],
6: [("A ENTRADA É PARCELADA", "PARCELADA", None), ("ENQUANTO A OBRA SOBE.", "OBRA", "enquanto")],
7: [("E QUANDO A OBRA FICA PRONTA,", "PRONTA,", None), ("CHEGA A CHAVE.", "CHAVE.", "chega")],
8: [("A PARTIR DAÍ,", "DAÍ,", None), ("O ALUGUEL PODE SUMIR.", "SUMIR.", "o")],
9: [("O QUE VOCÊ PAGAVA", "PAGAVA", None), ("PRO DONO DO IMÓVEL", "IMÓVEL", "pro"), ("VAI PRO SEU PRÓPRIO APÊ.", "APÊ.", "vai")],
10: [("E VOCÊ MUDA", "MUDA", None), ("PRO QUE É SEU.", "SEU.", "para")],
11: [("COM A SUA CARA,", "CARA,", None), ("DO SEU JEITO.", "JEITO.", "do")],
12: [("E FECHANDO ATÉ O NATAL,", "NATAL,", None), ("TEM CONDIÇÕES ESPECIAIS.", "ESPECIAIS.", "tem")],
}
LEG = []
for f, ch in C.items():
    end = S[f-1] + DU[f-1] + 0.15
    st = [S[f-1] if c[2] is None else wt(f, c[2], 0, exact=True) for c in ch]
    for k, (txt, kw, _) in enumerate(ch):
        t1 = st[k+1] if k+1 < len(ch) else end
        LEG.append([round(st[k], 2), round(t1, 2), txt, kw])
A = {"S": S, "DU": DU, "D": D, "cta": S[12], "WD": W, "LEG": LEG}
F = lambda n: S[n-1]
E = lambda n, t: [n, round(t, 2)]
T = F(13)
EV = [E("fast-whoosh", .2), E("pop", .6)]
EV += [E("pop", wt(2, "duvida")+.05), E("pop", wt(2, "trava")), E("pop", wt(2, "muita")), E("pop", wt(2, "gente")+.05)]
EV += [E("fast-whoosh", F(3)+.1), E("tick", F(3)+.5), E("tick", F(3)+.8), E("pop", wt(3, "como"))]
EV += [E("dull-thud", wt(4, "cabe")+.05), E("fast-whoosh", wt(4, "detalhe")-.1)]
EV += [E("pop", wt(5, "800")), E("fast-whoosh", F(5)+.1), E("tick", wt(5, "voce")), E("tick", wt(5, "entrada"))]
EV += [E("tick", F(6)+.12+i*.34) for i in range(5)]
EV += [E("pop", wt(7, "pronta")), E("fast-whoosh", wt(7, "chave")-.05), E("notification-ding", wt(7, "chave")+.55)]
EV += [E("tick", wt(8, "aluguel")), E("dull-thud", wt(8, "sumir")+.12)]
EV += [E("tick", wt(9, "pagava")+.1+i*.3) for i in range(4)] + [E("pop", wt(9, "app")-.1)]
EV += [E("fast-whoosh", F(10)), E("pop", F(10)+1.05)]
EV += [E("pop", wt(11, "cara")), E("dull-thud", wt(11, "cara")+.25)]
EV += [E("dull-thud", wt(12, "natal")+.05), E("fast-whoosh", wt(12, "condicoes")-.05), E("pop", wt(12, "especiais")-.05)]
EV += [E("fast-whoosh", T-.6), E("pop", T+.02)] + [E("pop", T+x) for x in (.5, .95, 1.4, 1.8, 2.1, 2.35)]
A["EV"] = EV
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print(D, len(LEG), len(EV))
for l in LEG: print(l)
