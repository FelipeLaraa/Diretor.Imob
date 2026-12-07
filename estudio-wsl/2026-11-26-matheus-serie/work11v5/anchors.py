import json
V = json.load(open("vtimes.json")); S = V["starts"]; DU = V["durs"]
W = json.load(open("words.json"))
D = round(V["voice_end"] + 2.0, 2)
# (text, keyword, index of the word where the chunk starts, offset)
C = {
1: [("REFORMA<br>TRIBUTÁRIA", "TRIBUTÁRIA", 0, 0), ("NÃO TEM NADA<br>A VER COMIGO.", "COMIGO.", 2, 0)],
2: [("EU ESCUTO ISSO", "ESCUTO", 0, 0), ("TODA SEMANA.", "SEMANA.", 3, 0)],
3: [("SERÁ?", "SERÁ?", 0, 0)],
4: [("TEM, SIM,", "SIM,", 0, 0), ("SE VOCÊ QUER<br>SAIR DO ALUGUEL.", "ALUGUEL.", 2, 0)],
5: [("ELA VAI MUDAR", "MUDAR", 0, 0), ("A VENDA DE<br>IMÓVEL NOVO.", "NOVO.", 3, 0)],
6: [("E O PRIMEIRO APÊ", "PRIMEIRO", 0, 0), ("DA MAIORIA<br>DAS PESSOAS", "PESSOAS", 4, 0), ("É IMÓVEL NOVO.", "NOVO.", 8, 0)],
7: [("OU SEJA:", "SEJA:", 0, 0), ("SE O SEU PLANO", "PLANO", 2, 0), ("É SAIR DO ALUGUEL,", "ALUGUEL,", 6, 0), ("ISSO É COM VOCÊ.", "VOCÊ.", 10, 0)],
8: [("AGORA OLHA", "OLHA", 0, 0), ("ESSES DOIS.", "DOIS.", 2, 0)],
9: [("ESSE AQUI<br>ENTENDE ANTES", "ENTENDE", 0, 0), ("E ESCOLHE<br>COM CALMA.", "CALMA.", 4, -0.12)],
10: [("ESSE DEIXA<br>PRA DEPOIS", "DEPOIS", 0, 0), ("E DECIDE<br>NA PRESSA.", "PRESSA.", 4, 0)],
11: [("FECHA CORRENDO,", "CORRENDO,", 0, 0), ("SEM COMPARAR,", "COMPARAR,", 2, 0), ("SEM FAZER A CONTA.", "CONTA.", 4, 0)],
12: [("QUAL DOS DOIS", "DOIS", 0, 0), ("VOCÊ QUER SER?", "SER?", 3, 0)],
13: [("DÁ PRA SER<br>O PRIMEIRO.", "PRIMEIRO.", 0, 0), ("É SÓ COMEÇAR", "COMEÇAR", 5, 0), ("A ENTENDER AGORA.", "AGORA.", 8, 0)],
14: [("E FECHANDO<br>ATÉ O NATAL,", "NATAL,", 0, 0), ("TEM CONDIÇÕES<br>ESPECIAIS.", "ESPECIAIS.", 5, 0)],
}
LEG = []
for f, ch in C.items():
    end = S[f-1] + DU[f-1] + 0.15
    st = [S[f-1] if c[2] == 0 else W[f-1][c[2]]["s"] + c[3] for c in ch]
    for k, c in enumerate(ch):
        t1 = st[k+1] if k+1 < len(ch) else end
        LEG.append([round(st[k], 2), round(t1, 2), c[0], c[1], k == 0])
F = lambda n: S[n-1]
E = lambda n, t, g=0: [n, round(t, 2), g]
EV = []
# freezes: flash sfx
for t in (3.95, 7.8, 12.2, 20.3): EV.append(E("flash", t, -4 if t == 3.95 else 0))
# whooshes: pans + exit to CTA
EV += [E("fast-whoosh", 6.4), E("fast-whoosh", 14.0), E("fast-whoosh", 29.0)]
# marker strokes (risco)
for t in (4.62, 4.9, 7.9, 10.1, 12.3, 15.0, 20.42, 20.72, 21.12, 22.8): EV.append(E("marker", t))
# pops: balloon, minis, MITO, seal, queue, badges, plan
EV += [E("pop", 0.3)]
EV += [E("pop", 2.45 + 0.2 * i) for i in range(6)]
EV += [E("dull-thud", 5.3)]
EV += [E("pop", 7.1), E("pop", 7.45)]
EV += [E("pop", 9.0 + 0.1 * i) for i in range(5)]
EV += [E("pop", 10.7)]
EV += [E("pop", 12.25)]
EV += [E("pop", 14.7), E("pop", 14.8), E("pop", 14.95), E("pop", 15.05)]
EV += [E("tick", 16.1), E("tick", 17.15)]
EV += [E("tick", 18.4), E("tick", 19.0)]
EV += [E("dull-thud", 21.0)]
EV += [E("pop", 23.05)]
EV += [E("notification-ding", 24.3), E("pop", 24.3)]
EV += [E("dull-thud", 26.85)]
EV.sort(key=lambda e: e[1])
A = {"S": S, "DU": DU, "D": D, "cta": S[14], "WD": W, "LEG": LEG, "EV": EV}
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print(D, len(LEG), len(EV))
for l in LEG: print(l)
