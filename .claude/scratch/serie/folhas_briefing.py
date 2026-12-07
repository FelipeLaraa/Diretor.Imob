# Ficha de briefing A4 (impressa) - 10 roteiros do decorado. Dados de floyd10.py (R, CTAS, TEC).
import sys, os, re
from PIL import Image, ImageDraw, ImageFont
SRC, FD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(SRC, encoding="utf-8").read()
ns = {}; exec(src[src.index("CTAS ="):src.index("for i, (slug")], ns)
R, CTAS, TEC = ns["R"], ns["CTAS"], ns["TEC"]
os.makedirs(OUT, exist_ok=True)
W, H = 2480, 3508; M = 170
INK, TXT, MUT, LINE, ROW, ACC = (24, 26, 30), (40, 42, 48), (125, 128, 135), (205, 208, 214), (244, 245, 247), (13, 34, 56)
def osw(s):
    f = ImageFont.truetype(FD + "/Oswald.ttf", s)
    try: f.set_variation_by_name("Bold")
    except Exception: pass
    return f
BB = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-Bold.ttf", s)
BX = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-ExtraBold.ttf", s)
def dur(t):
    n = len(t.split()); return f"~{max(2, round(n / 2.6))} s"
for i, (slug, prot, ang, gan, meio, onde, conf) in enumerate(R, 1):
    CTA = CTAS[(i - 1) % 5]
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    def wrap(t, f, mw):
        o, c = [], ""
        for w in t.split():
            n = (c + " " + w).strip()
            if d.textlength(n, font=f) > mw and c: o.append(c); c = w
            else: c = n
        return o + [c]
    # cabecalho
    d.rectangle((0, 0, W, 22), fill=ACC)
    d.text((M, 120), "FICHA DE GRAVAÇÃO  ·  DECORADO", font=BB(46), fill=MUT)
    d.text((W - M, 112), f"{i:02d} / 10", font=osw(64), fill=ACC, anchor="ra")
    d.text((M, 180), prot.upper(), font=osw(120), fill=INK)
    y = 360
    d.line((M, y, W - M, y), fill=INK, width=4); y += 30
    meta = [("CORRETOR", ""), ("DATA", ""), ("CÂMERA", "celular em pé · 4K 60fps")]
    cw = [(W - 2 * M) * 0.42, (W - 2 * M) * 0.22, (W - 2 * M) * 0.36]; x = M
    for (k, v), w in zip(meta, cw):
        d.text((x, y), k, font=BB(34), fill=MUT)
        if v: d.text((x, y + 44), v, font=BB(44), fill=TXT)
        else: d.line((x, y + 96, x + w - 60, y + 96), fill=LINE, width=3)
        x += w
    y += 140
    d.line((M, y, W - M, y), fill=LINE, width=2); y += 50
    # tabela
    cols = [M, M + 120, M + 640, W - M - 190, W - M]   # # | onde/angulo | fala | duracao
    d.text((cols[0], y), "#", font=BB(34), fill=MUT)
    d.text((cols[1], y), "ETAPA · ONDE / ÂNGULO", font=BB(34), fill=MUT)
    d.text((cols[2] + 30, y), "FALA", font=BB(34), fill=MUT)
    d.text((cols[4], y), "DURAÇÃO", font=BB(34), fill=MUT, anchor="ra"); y += 56
    d.line((M, y, W - M, y), fill=INK, width=3)
    lugar = onde.replace(", SENTADO", "").replace("NA ", "pela ").replace("NO ", "pelo ").lower()
    if slug[3:] in ("pagamento", "troca-nao-soma", "primeiro-imovel", "localizacao", "lazer"): lugar = "pelo decorado inteiro"
    rows = [("ETAPA 1", "De frente, parado no tripé", [("Abertura", gan)], None)]
    rows.append(("", "Mesma posição, logo em seguida", [("Fechamento", CTA)], None))
    rows.append(("ETAPA 2", "Andando, sem falar", [(None, f"Sem fala. Caminhe devagar {lugar}, celular firme, Modo Ação.")], "30–60 s"))
    for k, f in enumerate(meio):
        rows.append(("ETAPA 3" if k == 0 else "", (onde.capitalize() + " · " + ang) if k == 0 else "Mesma posição", [(f"Fala {k+1}", f)], None))
    n = 0
    for et, where, items, dd in rows:
        n += 1; y0 = y + 26; yy = y0
        if et: d.text((cols[1], yy), et, font=BX(36), fill=ACC); yw = yy + 46
        else: yw = yy
        for l in wrap(where, BB(36), cols[2] - cols[1] - 40): d.text((cols[1], yw), l, font=BB(36), fill=MUT); yw += 44
        yf = y0
        for lab, txt in items:
            if lab: d.text((cols[2] + 30, yf), lab.upper(), font=BB(30), fill=MUT); yf += 40
            if txt.startswith("["):
                d.text((cols[2] + 30, yf), "Complete no decorado: " + txt.strip("[]"), font=BB(36), fill=MUT); yf += 70
                for _ in range(2): d.line((cols[2] + 30, yf + 30, cols[3] - 30, yf + 30), fill=(150, 153, 160), width=3); yf += 80
                dd2 = "~5 s"
            else:
                big = osw(52) if lab else BB(42)
                for l in wrap(txt, big, cols[3] - cols[2] - 60): d.text((cols[2] + 30, yf), l, font=big, fill=INK if lab else TXT); yf += 70 if lab else 52
                dd2 = dur(txt)
        d.text((cols[0], y0), f"{n:02d}", font=osw(48), fill=INK)
        d.text((cols[4], y0 + (40 if items[0][0] else 0)), dd or dd2, font=BB(40), fill=TXT, anchor="ra")
        y = max(yw, yf) + 26
        d.line((M, y, W - M, y), fill=LINE, width=2)
    # rodape: checklist
    y = y + 90
    d.rectangle((M, y, W - M, y + 4), fill=INK); y += 40
    d.text((M, y), "CHECKLIST TÉCNICO", font=BX(44), fill=INK)
    d.text((W - M, y + 6), "marque antes de gravar", font=BB(34), fill=MUT, anchor="ra"); y += 80
    colw = (W - 2 * M) // 2
    for j, t in enumerate(TEC):
        x = M + (j % 2) * colw; yy = y + (j // 2) * 110
        d.rectangle((x, yy + 6, x + 40, yy + 46), outline=INK, width=4)
        for li, l in enumerate(wrap(t, BB(40), colw - 110)): d.text((x + 66, yy + li * 46), l, font=BB(40), fill=TXT)
    y += ((len(TEC) + 1) // 2) * 110 + 20
    d.line((M, y, W - M, y), fill=LINE, width=2); y += 30
    d.text((M, y), "Não filmar nome, logo, placa ou fachada do empreendimento.  Grave as etapas na ordem 1, 2 e 3.", font=BB(36), fill=MUT)
    print(slug, "fim", y, "de", H)
    im.save(f"{OUT}/folha-{slug}.pdf", resolution=300)
    im.resize((1240, 1754), Image.LANCZOS).save(f"{OUT}/folha-{slug}.png")
