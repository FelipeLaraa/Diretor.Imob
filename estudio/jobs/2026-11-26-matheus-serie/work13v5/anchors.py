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
# (texto, palavra-chave, palavra de inicio, ocorrencia; None = inicio da fala)
C = {
1: [("SABIA QUE TEM<br>GENTE", "GENTE", None, 0), ("QUE SAI DO<br>ALUGUEL", "ALUGUEL", "que", 1), ("E AINDA SOBE<br>DE APÊ?", "APÊ?", "e", 0)],
2: [("ISSO TEM NOME:", "NOME:", None, 0), ("HOUSE FLIP.", "FLIP.", "house", 0)],
3: [("E NÃO É COISA<br>SÓ DE", "SÓ", None, 0), ("INVESTIDOR<br>RICO.", "RICO.", "investidor", 0)],
4: [("FUNCIONA<br>ASSIM, Ó.", "ASSIM,", None, 0)],
5: [("VOCÊ ENTRA<br>NA PLANTA", "PLANTA", None, 0), ("COM OITOCENTOS<br>REAIS.", "REAIS.", "com", 0)],
6: [("PAGA A ENTRADA<br>AOS POUQUINHOS,", "POUQUINHOS,", None, 0), ("ENQUANTO A<br>OBRA SOBE.", "SOBE.", "enquanto", 0)],
7: [("E ENQUANTO A<br>OBRA SOBE,", "SOBE,", None, 0), ("O APÊ PODE<br>VALORIZAR.", "VALORIZAR.", "ap", 0)],
8: [("AÍ VOCÊ<br>VENDE.", "VENDE.", None, 0)],
9: [("E USA ISSO PRA", "USA", None, 0), ("ENTRAR NUM<br>APÊ MAIOR.", "MAIOR.", "entrar", 0)],
10: [("COM MAIS<br>ESPAÇO,", "ESPAÇO,", None, 0), ("NUM BAIRRO<br>MELHOR,", "MELHOR,", "num", 0), ("DO JEITO QUE<br>VOCÊ QUERIA.", "QUERIA.", "do", 0)],
11: [("DO PRIMEIRO APÊ<br>PRO PRÓXIMO.", "PRÓXIMO.", None, 0), ("SEM VOLTAR<br>PRO ALUGUEL.", "ALUGUEL.", "sem", 0)],
12: [("É ASSIM QUE<br>MUITA GENTE", "GENTE", None, 0), ("VAI SUBINDO<br>DE DEGRAU.", "DEGRAU.", "vai", 0)],
13: [("E COMEÇA<br>COM UM", "COMEÇA", None, 0), ("PASSO<br>PEQUENO.", "PEQUENO.", "passo", 0)],
}
LEG = []
for f, ch in C.items():
    end = S[f-1] + DU[f-1] + 0.15
    st = [S[f-1] if c[2] is None else wt(f, c[2], c[3], exact=(len(nrm(c[2])) <= 3)) for c in ch]
    for k, (txt, kw, _, _o) in enumerate(ch):
        t1 = st[k+1] if k+1 < len(ch) else end
        LEG.append([round(st[k], 2), round(t1, 2), txt, kw])
A = {"S": S, "DU": DU, "D": D, "cta": S[13], "WD": W, "LEG": LEG}
F = lambda n: S[n-1]
E = lambda n, t: [n, round(t, 2)]
T = F(14)
EV = [E("pop", .27), E("tick", .45), E("tick", .85), E("tick", 1.25)]
EV += [E("pop", wt(2, "house")), E("fast-whoosh", wt(2, "flip")-.05)]
EV += [E("pop", wt(3, "investidor")-.1), E("tick", wt(3, "rico")+.02), E("tick", wt(3, "rico")+.22)]
EV += [E("pop", F(4)+.05), E("pop", F(4)+.35), E("pop", F(4)+.65)]
EV += [E("fast-whoosh", F(5)-.05), E("pop", wt(5, "planta")+.1), E("pop", wt(5, "oitocentos")+.05)]
EV += [E("tick", F(6)+.12+i*.36) for i in range(5)] + [E("fast-whoosh", wt(6, "obra")-.1)]
EV += [E("fast-whoosh", F(7)+.3), E("notification-ding", wt(7, "valorizar")+.15)]
EV += [E("dull-thud", wt(8, "vende")+.05)]
EV += [E("fast-whoosh", F(9)+.05), E("pop", wt(9, "maior")-.05)]
EV += [E("pop", wt(10, "espaco")+.2), E("pop", wt(10, "bairro")+.2), E("pop", wt(10, "bairro")+.5), E("notification-ding", wt(10, "queria")+.1)]
EV += [E("fast-whoosh", F(11)+.05)]
EV += [E("fast-whoosh", F(12)+.1), E("pop", wt(12, "subindo")+.35)]
EV += [E("notification-ding", wt(13, "passo")-.05)]
EV += [E("fast-whoosh", T-.6), E("pop", T+.02)] + [E("pop", T+.4+i*.38) for i in range(9)]
A["EV"] = EV
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print(D, len(LEG), len(EV))
for l in LEG: print(l)
