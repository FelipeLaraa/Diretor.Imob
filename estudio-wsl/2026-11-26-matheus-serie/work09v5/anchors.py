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
# (text, keyword, anchor word or None, occ)
C = {
1: [("REFORMA TRIBUTÁRIA", "TRIBUTÁRIA", None, 0), ("EM TRINTA SEGUNDOS.", "SEGUNDOS.", "em", 0), ("VALENDO.", "VALENDO.", "valendo", 0)],
2: [("SEM ECONOMÊS,", "ECONOMÊS,", None, 0), ("PROMETO.", "PROMETO.", "prometo", 0)],
3: [("PARECE COISA DE JORNAL, NÉ?", "JORNAL,", None, 0), ("CHATO E LONGE DE VOCÊ.", "LONGE", "chato", 0)],
4: [("MAS PRESTA ATENÇÃO NISSO.", "ATENÇÃO", None, 0)],
5: [("A REFORMA MUDA", "MUDA", None, 0), ("OS IMPOSTOS DO PAÍS.", "IMPOSTOS", "os", 0)],
6: [("MUDA O IMPOSTO DO MERCADO,", "MERCADO,", None, 0), ("DO SERVIÇO,", "SERVIÇO,", "do", 1), ("DE QUASE TUDO.", "TUDO.", "de", 0)],
7: [("E IMÓVEL NOVO", "NOVO", None, 0), ("ENTRA NISSO.", "NISSO.", "entra", 0)],
8: [("OU SEJA:", "SEJA:", None, 0), ("A VENDA DE IMÓVEL NOVO", "VENDA", "a", 0), ("VAI MUDAR.", "MUDAR.", "vai", 0)],
9: [("SE VOCÊ QUER COMPRAR", "COMPRAR", None, 0), ("O PRIMEIRO APÊ,", "APÊ,", "o", 0), ("É COM VOCÊ MESMO.", "MESMO.", "e", 0)],
10: [("QUEM ENTENDE ANTES,", "ENTENDE", None, 0), ("DECIDE MELHOR.", "MELHOR.", "decide", 0)],
11: [("ESCOLHE COM CALMA,", "CALMA,", None, 0), ("COMPARA E FAZ A CONTA CERTA.", "CONTA", "compar", 0)],
12: [("SEM SUSTO", "SUSTO", None, 0), ("E SEM PRESSA.", "PRESSA.", "e", 0)],
13: [("E NÃO PRECISA", "PRECISA", None, 0), ("ENTENDER SOZINHO.", "SOZINHO.", "entender", 0)],
}
LEG = []
for f, ch in C.items():
    end = S[f-1] + DU[f-1] + 0.15
    st = [S[f-1] if c[2] is None else wt(f, c[2], c[3], exact=c[2] in ("em","os","do","de","a","vai","o","e")) for c in ch]
    for k, c in enumerate(ch):
        t1 = st[k+1] if k+1 < len(ch) else end
        LEG.append([round(st[k], 2), round(t1, 2), c[0], c[1]])
A = {"S": S, "DU": DU, "D": D, "cta": S[13], "WD": W, "LEG": LEG}
F = lambda n: S[n-1]
E = lambda n, t: [n, round(t, 2)]
T = F(14)
EV = [E("fast-whoosh", .2), E("dull-thud", .55), E("pop", .32)]
EV += [E("pop", F(2)+.6)]
EV += [E("fast-whoosh", wt(3, "chato")-.05)]
EV += [E("pop", F(4)+.3), E("fast-whoosh", F(4)+.8)]
EV += [E("dull-thud", F(5)+.05), E("pop", F(5)+.25)]
EV += [E("pop", wt(6, "mercado")), E("pop", wt(6, "servico")), E("tick", wt(6, "tudo")+.1)]
EV += [E("fast-whoosh", F(7)+.05), E("dull-thud", F(7)+.75), E("pop", F(7)+.8)]
EV += [E("fast-whoosh", F(8)+.12), E("tick", F(8)+.6)]
EV += [E("pop", F(9)+.15)]
EV += [E("fast-whoosh", F(10)), E("pop", F(10)+1.2)]
EV += [E("pop", F(11)+.05), E("tick", wt(11, "compar")+.1), E("tick", wt(11, "conta")+.1)]
EV += [E("dull-thud", F(12)+.05), E("notification-ding", F(12)+.25)]
EV += [E("fast-whoosh", F(13)), E("tick", F(13)+1.3)]
EV += [E("fast-whoosh", T-.6), E("pop", T+.02)] + [E("pop", T+x) for x in (.15, .5, .9, 1.3, 1.65)]
A["EV"] = EV
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print(D, len(LEG), len(EV))
for l in LEG: print(l)
