import json, re
V = json.load(open("vtimes.json")); S = [None] + V["starts"]  # 1-based
W = [None] + json.load(open("words.json"))
D = round(V["voice_end"] + 1.55, 2)

def norm(x): return re.sub(r"[^\wà-ú$]", "", x.lower())
def wf(line, w, occ=0):
    n = 0
    for x in W[line]:
        if norm(x["w"]) == w:
            if n == occ: return x["s"]
            n += 1
    raise SystemExit(f"word not found {line} {w}")

A = {}
A["S"] = S[1:]
A["D"] = D
A["arr1"] = round(S[2] + 0.1, 2); A["dep1"] = 2.6
for L in (3, 4, 5):
    A[f"dep{L}"] = round(S[L] - 0.7, 2); A[f"arr{L}"] = round(S[L] + 0.5, 2)
A["cup1"] = wf(2, "barzinho"); A["tag150"] = wf(2, "cento")
A["cup2"] = wf(3, "rolê"); A["bag"] = wf(3, "delivery"); A["tag400"] = wf(3, "400")
A["plate"] = wf(4, "almoço"); A["tag250"] = wf(4, "250")
A["extrato"] = wf(5, "extrato"); A["conta"] = wf(5, "conta"); A["tag800"] = wf(5, "800")
A["cal"] = wf(6, "sábado"); A["flip"] = wf(6, "vem"); A["loop1"] = wf(6, "tem"); A["ghost"] = wf(6, "novo"); A["outro"] = wf(6, "outro")
A["lupa"] = wf(7, "imagina"); A["focus"] = wf(7, "desses")
A["roll"] = round(S[8] + 0.3, 2); A["parcela"] = wf(8, "parcela"); A["entrada"] = wf(8, "entrada")
A["cup9"] = wf(9, "saindo"); A["brick"] = wf(9, "troca"); A["place"] = wf(9, "tijolo")
A["dinheiro"] = wf(10, "dinheiro"); A["parede"] = wf(10, "parede"); A["porta"] = wf(10, "porta"); A["chave"] = wf(10, "chave")
A["cta"] = S[11]

# legend chunks: (text, kw, first word index)
C = {
1: [("SEU FIM DE<br>SEMANA CUSTA", "CUSTA", 0), ("UMA ENTRADA<br>DE APÊ.", "ENTRADA", 5), ("E VOCÊ NEM<br>PERCEBE.", "PERCEBE.", 9)],
2: [("SEXTA,", "SEXTA,", 0), ("AQUELE BARZINHO", "BARZINHO", 1), ("DEPOIS DO TRAMPO:", "TRAMPO:", 3), ("R$ 150.", "150.", 6)],
3: [("SÁBADO,", "SÁBADO,", 0), ("ROLÊ COM A GALERA", "GALERA", 1), ("E UM DELIVERY<br>NA VOLTA:", "DELIVERY", 5), ("R$ 400.", "400.", 10)],
4: [("DOMINGO,", "DOMINGO,", 0), ("ALMOÇO FORA", "FORA", 1), ("COM A FAMÍLIA:", "FAMÍLIA:", 3), ("R$ 250.", "250.", 6)],
5: [("SEGUNDA DE MANHÃ,", "MANHÃ,", 0), ("VOCÊ ABRE<br>O EXTRATO", "EXTRATO", 3), ("E A CONTA<br>JÁ DEU", "CONTA", 7), ("R$ 800.", "800.", 12)],
6: [("SÓ QUE SÁBADO", "SÁBADO", 0), ("QUE VEM TEM<br>DE NOVO.", "NOVO.", 3), ("E NO OUTRO<br>TAMBÉM.", "OUTRO", 8)],
7: [("AGORA IMAGINA", "IMAGINA", 0), ("PEGAR SÓ UM", "UM", 2), ("DESSES FINS<br>DE SEMANA", "SEMANA", 5), ("POR MÊS.", "MÊS.", 9)],
8: [("E TRANSFORMAR", "TRANSFORMAR", 0), ("EM R$ 800", "800", 2), ("DE PARCELA", "PARCELA", 6), ("DA ENTRADA<br>DO SEU APÊ.", "ENTRADA", 8)],
9: [("VOCÊ CONTINUA<br>SAINDO.", "SAINDO.", 0), ("SÓ TROCA UM ROLÊ", "ROLÊ", 3), ("POR UM TIJOLO.", "TIJOLO.", 7)],
10: [("E O DINHEIRO", "DINHEIRO", 0), ("NÃO SOME<br>NA SEGUNDA.", "SEGUNDA.", 3), ("ELE VIRA PAREDE,", "PAREDE,", 7), ("PORTA,", "PORTA,", 10), ("CHAVE.", "CHAVE.", 11)],
}
LEG = []
for L, ch in C.items():
    ws = W[L]
    for k, (txt, kw, i0) in enumerate(ch):
        t0 = ws[i0]["s"]
        t1 = ws[ch[k + 1][2]]["s"] if k + 1 < len(ch) else ws[-1]["e"] + 0.25
        LEG.append([round(t0, 2), round(t1, 2), txt, kw])
A["LEG"] = LEG

SFX = lambda n, t: (n, round(t, 2))
EV = [SFX("fast-whoosh", 2.55), SFX("pop", A["cup1"]), SFX("tick", A["tag150"]),
 SFX("fast-whoosh", A["dep3"]), SFX("pop", A["cup2"]), SFX("pop", A["bag"]), SFX("tick", A["tag400"]),
 SFX("fast-whoosh", A["dep4"]), SFX("pop", A["plate"]), SFX("tick", A["tag250"]),
 SFX("fast-whoosh", A["dep5"]), SFX("fast-whoosh", A["extrato"]), SFX("tick", A["conta"] + 0.9), SFX("pop", A["tag800"]),
 SFX("dull-thud", A["cal"]), SFX("tick", A["flip"]), SFX("pop", A["ghost"]), SFX("pop", A["ghost"] + 0.15), SFX("pop", A["ghost"] + 0.3), SFX("pop", A["outro"]),
 SFX("fast-whoosh", A["lupa"]), SFX("tick", A["focus"]),
 SFX("fast-whoosh", A["roll"]), SFX("pop", A["parcela"]), SFX("pop", A["entrada"]),
 SFX("pop", A["cup9"]), SFX("tick", A["brick"]), SFX("dull-thud", A["place"]),
 SFX("pop", A["parede"]), SFX("pop", A["porta"]), SFX("notification-ding", A["chave"]),
 SFX("fast-whoosh", A["cta"] - 0.3)]
for dt in (0, .45, .9, 1.25, 1.55, 1.8): EV.append(SFX("pop", A["chave"] + 0.05 + dt))
A["EV"] = EV
json.dump(A, open("anchors.json", "w"), ensure_ascii=False)
print({k: v for k, v in A.items() if k not in ("LEG", "EV")})
