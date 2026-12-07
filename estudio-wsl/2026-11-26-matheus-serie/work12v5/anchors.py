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
# (texto, palavra-chave, palavra de inicio; None = inicio da fala)
C = {
1: [("TRÊS COISAS<br>PRA RESOLVER", "RESOLVER", None), ("ANTES DO<br>ANO VIRAR.", "VIRAR.", "antes")],
2: [("SE VOCÊ QUER 2027", "2027", None), ("FORA DO ALUGUEL,", "ALUGUEL,", "fora"), ("SALVA ESSE VÍDEO.", "SALVA", "salva")],
3: [("UM: SABER QUANTO", "QUANTO", None), ("JÁ SAI DO SEU BOLSO", "BOLSO", "ja"), ("TODO MÊS.", "MÊS.", "todo")],
4: [("ALUGUEL, DELIVERY,", "DELIVERY,", None), ("APLICATIVO.", "APLICATIVO.", "aplicativo"), ("COLOCA TUDO<br>NO PAPEL.", "PAPEL.", "coloca")],
5: [("QUANDO VOCÊ VÊ", "VÊ", None), ("TUDO JUNTO,", "JUNTO,", "tudo"), ("MUITA COISA<br>FICA CLARA.", "CLARA.", "muita")],
6: [("DOIS: FAZER A", "DOIS:", None), ("SIMULAÇÃO DO SEU", "SIMULAÇÃO", "simulacao"), ("FINANCIAMENTO.", "FINANCIAMENTO.", "financiamento")],
7: [("ALI VOCÊ VÊ", "VÊ", None), ("QUANTO CABE", "CABE", "quanto"), ("NO SEU BOLSO", "BOLSO", "no"), ("DE VERDADE.", "VERDADE.", "de")],
8: [("TRÊS: APROVEITAR", "APROVEITAR", None), ("AS CONDIÇÕES<br>ESPECIAIS", "ESPECIAIS", "as"), ("ATÉ O NATAL.", "NATAL.", "ate")],
9: [("QUEM FECHA ANTES,", "ANTES,", None), ("COMEÇA O ANO", "ANO", "comeca"), ("COM A CHAVE<br>NO CAMINHO.", "CHAVE", "com")],
10: [("PARECE POUCO,", "POUCO,", None), ("MAS É ISSO QUE", "ISSO", "mas"), ("SEPARA QUEM FICA", "FICA", "separa"), ("DE QUEM MUDA.", "MUDA.", "de")],
11: [("E DÁ PRA RESOLVER", "RESOLVER", None), ("AS TRÊS NUMA", "TRÊS", "as"), ("CONVERSA SÓ.", "SÓ.", "conversa")],
}
LEG = []
for f, ch in C.items():
    end = S[f-1] + DU[f-1] + 0.15
    st = [S[f-1] if c[2] is None else wt(f, c[2], 0, exact=(len(nrm(c[2])) <= 3)) for c in ch]
    for k, (txt, kw, _) in enumerate(ch):
        t1 = st[k+1] if k+1 < len(ch) else end
        LEG.append([round(st[k], 2), round(t1, 2), txt, kw])
A = {"S": S, "DU": DU, "D": D, "cta": S[11], "WD": W, "LEG": LEG}
F = lambda n: S[n-1]
E = lambda n, t: [n, round(t, 2)]
T = F(12)
EV = [E("pop", .25), E("tick", 1.6), E("pop", wt(2, "2027")), E("tick", wt(2, "aluguel")), E("pop", wt(2, "salva"))]
EV += [E("fast-whoosh", F(3)+.05), E("pop", wt(3, "quanto")+.05), E("tick", wt(3, "mes")+.12)]
EV += [E("fast-whoosh", F(4)-.1), E("pop", F(4)+.5), E("pop", wt(4, "delivery")+.45), E("pop", wt(4, "aplicativo")+.45)]
EV += [E("tick", wt(4, "coloca")+.1), E("tick", wt(4, "coloca")+.35), E("tick", wt(4, "papel")+.05)]
EV += [E("fast-whoosh", F(5)+.1), E("dull-thud", wt(5, "junto")+.6), E("notification-ding", wt(5, "clara")+.05)]
EV += [E("fast-whoosh", F(6)+.05), E("pop", F(6)+.5), E("tick", wt(6, "financiamento")+.65)]
EV += [E("fast-whoosh", F(7)+.05), E("tick", wt(7, "quanto")-.1), E("tick", wt(7, "quanto")+.15), E("dull-thud", wt(7, "cabe")+.05)]
EV += [E("fast-whoosh", F(8)+.05), E("pop", F(8)+.45), E("tick", wt(8, "natal")+.2)]
EV += [E("fast-whoosh", F(9)+.05), E("pop", wt(9, "ano")), E("fast-whoosh", wt(9, "chave")-.05), E("notification-ding", wt(9, "caminho")+.35)]
EV += [E("pop", F(10)+.1), E("fast-whoosh", wt(10, "isso")-.1), E("dull-thud", wt(10, "separa")+.25), E("pop", wt(10, "muda"))]
EV += [E("pop", F(11)+.1), E("pop", wt(11, "resolver")+.1), E("pop", wt(11, "tres")), E("pop", wt(11, "conversa")+.1)]
EV += [E("fast-whoosh", T-.6), E("pop", T+.02)] + [E("pop", T+.4+i*.38) for i in range(9)]
A["EV"] = EV
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print(D, len(LEG), len(EV))
for l in LEG: print(l)
