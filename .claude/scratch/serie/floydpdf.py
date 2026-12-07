import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
FD, K, E = sys.argv[1], sys.argv[2], sys.argv[3]
OUT = "/mnt/c/Users/Felipe/Downloads/Floyd-Kit-Captacao.pdf"
W, H = 1754, 1240
NAVY, PET, GOLD, PAPER, GREY, WHITE, INK = (13, 34, 56), (47, 111, 168), (242, 179, 61), (246, 243, 236), (105, 112, 120), (255, 255, 255), (20, 24, 30)
LINE, DEEP, SOFT = (34, 62, 94), (24, 52, 82), (232, 226, 214)
USER, WORD = "corretorfloyd", "JAGUARÉ"
def O(s, w=700):
    f = ImageFont.truetype(FD + "/Oswald.ttf", s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
B = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-ExtraBold.ttf", s)
R = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-Bold.ttf", s)
frame = lambda n: Image.open(f"{K}/{n}.png").convert("RGB")
art = lambda n: Image.open(f"{E}/{n}.png").convert("RGB")
pages = []

def wrap(d, t, f, mw):
    o, c = [], ""
    for w in t.split():
        n = (c + " " + w).strip()
        if d.textlength(n, font=f) > mw and c: o.append(c); c = w
        else: c = n
    return o + [c]
def para(d, x, y, t, f, col, mw, lh):
    for l in wrap(d, t, f, mw): d.text((x, y), l, font=f, fill=col); y += lh
    return y
def cover(im, w, h, cx=.5, cy=.5):
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(cx, cy))
def shade(im, y0, y1, a0, a1):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for y in range(y0, y1): od.line((0, y, im.width, y), fill=(6, 18, 32, int(a0 + (a1 - a0) * (y - y0) / max(1, y1 - y0))))
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
def dots(d, x, y, items, f, col, mw, lh, gap=16):
    for t in items:
        d.ellipse((x, y + lh // 2 - 9, x + 18, y + lh // 2 + 9), fill=GOLD)
        y = para(d, x + 38, y, t, f, col, mw - 38, lh) + gap
    return y
def center(d, cx, y, t, f, col, mw, lh):
    for l in wrap(d, t, f, mw): d.text((cx, y), l, font=f, fill=col, anchor="ma"); y += lh
    return y
def fit(d, t, fn, s, mw):
    while d.textlength(t, font=fn(s)) > mw and s > 20: s -= 1
    return fn(s)

SW, SH = 470, 1010
def missing():  # a foto que falta
    c = Image.new("RGB", (1080, 1350), DEEP); d = ImageDraw.Draw(c)
    d.ellipse((390, 330, 690, 630), fill=NAVY); d.ellipse((480, 390, 600, 510), fill=LINE); d.pieslice((420, 520, 660, 760), 180, 360, fill=LINE)
    d.text((540, 760), "SUA FOTO", font=O(120), fill=WHITE, anchor="mm"); d.text((540, 890), "NO DECORADO", font=O(120), fill=GOLD, anchor="mm")
    d.text((540, 1040), "É A ÚNICA QUE FALTA", font=B(60), fill=WHITE, anchor="mm")
    return c
def phone(kind, src, n=0):
    ph = Image.new("RGBA", (SW + 40, SH + 40), (0, 0, 0, 0)); pd = ImageDraw.Draw(ph)
    pd.rounded_rectangle((0, 0, SW + 39, SH + 39), 70, fill=(18, 18, 22))
    scr = Image.new("RGB", (SW, SH), WHITE); d = ImageDraw.Draw(scr)
    if kind == "feed":
        src = src.resize((SW, int(SW * src.height / src.width)), Image.LANCZOS)
        d.ellipse((18, 62, 66, 110), fill=PET); d.text((80, 86), USER, font=B(30), fill=INK, anchor="lm")
        d.text((SW - 24, 86), "•••", font=B(28), fill=INK, anchor="rm")
        scr.paste(src, (0, 130)); y = 130 + src.height + 16
        for i in range(3): d.ellipse((20 + i * 50, y, 54 + i * 50, y + 34), outline=INK, width=3)
        d.rectangle((SW - 50, y, SW - 22, y + 34), outline=INK, width=3)
        if n:
            d.rounded_rectangle((SW - 96, 146, SW - 16, 190), 22, fill=(20, 24, 30)); d.text((SW - 56, 168), f"1/{n}", font=B(28), fill=WHITE, anchor="mm")
            for i in range(n):
                cx = SW // 2 + 30 + (i - (n - 1) / 2) * 20; d.ellipse((cx - 6, y + 11, cx + 6, y + 23), fill=PET if i == 0 else (200, 204, 210))
        d.text((20, y + 54), USER, font=B(26), fill=INK); d.text((20 + d.textlength(USER + " ", font=B(26)), y + 54), "Comenta " + WORD + "...", font=R(26), fill=GREY)
    else:
        scr.paste(cover(src, SW, SH))
        if kind == "reel":
            scr = shade(scr, SH - 260, SH, 0, 170); d = ImageDraw.Draw(scr)
            for i in range(4): d.ellipse((SW - 56, 520 + i * 90, SW - 20, 556 + i * 90), outline=WHITE, width=3)
            d.ellipse((20, SH - 150, 60, SH - 110), fill=PET); d.text((72, SH - 130), USER, font=B(28), fill=WHITE, anchor="lm")
            d.text((20, SH - 90), "Comenta " + WORD + " que eu te", font=R(26), fill=WHITE); d.text((20, SH - 60), "mostro as opções", font=R(26), fill=WHITE)
        else:
            d = ImageDraw.Draw(scr); d.rounded_rectangle((16, 50, SW - 16, 56), 3, fill=WHITE)
            d.ellipse((18, 70, 58, 110), fill=PET); d.text((70, 90), USER, font=B(26), fill=WHITE, anchor="lm")
    m = Image.new("L", (SW, SH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, SW - 1, SH - 1), 52, fill=255)
    ph.paste(scr, (20, 20), m); pd.rounded_rectangle((SW / 2 - 50, 34, SW / 2 + 70, 62), 14, fill=(18, 18, 22))
    return ph

def group(stage, scol, title, why, impact, part, items, cta, px=770):
    PX = px; TW = PX - 140
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    d.rectangle((PX, 0, W, H), fill=NAVY)
    d.ellipse((1330, -120, 1830, 380), outline=LINE, width=3); d.ellipse((PX - 120, 760, PX + 260, 1140), outline=LINE, width=3)
    d.rectangle((0, 0, PX, H), fill=PAPER)
    n = len(items); pw = {3: 290, 4: 248}.get(n, 350); phh = int(pw * (SH + 40) / (SW + 40)); gap = {3: 32, 4: 28}.get(n, 70)
    x0 = PX + (W - PX - (n * pw + (n - 1) * gap)) // 2; y0 = (H - 190 - (phh + 130)) // 2 + 10
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for i in range(n): sd.rounded_rectangle((x0 + i * (pw + gap) + 14, y0 + 20, x0 + i * (pw + gap) + pw + 14, y0 + phh + 20), 44, fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(20)))
    items = [(*it, "")[:4] for it in items]
    for i, (ph, nm, ask, tag) in enumerate(items): im.alpha_composite(ph.resize((pw, phh), Image.LANCZOS), (x0 + i * (pw + gap), y0))
    im = im.convert("RGB"); d = ImageDraw.Draw(im)
    for i, (ph, nm, ask, tag) in enumerate(items):
        cx = x0 + i * (pw + gap) + pw // 2; y = y0 + phh + 34
        if tag:
            y -= 14; tw = d.textlength(tag, font=B(24)) + 32; late = tag.startswith("FALTA")
            d.rounded_rectangle((cx - tw / 2, y, cx + tw / 2, y + 40), 20, fill=WHITE if late else GOLD); d.text((cx, y + 20), tag, font=B(24), fill=NAVY, anchor="mm"); y += 50
        d.text((cx, y), nm, font=fit(d, nm, O, 34 if n < 4 else 27, pw), fill=WHITE, anchor="ma"); y += 48
        center(d, cx, y, "“" + ask + "”", R(30), (160, 196, 230), pw, 36)
    d.rounded_rectangle((PX + 40, H - 170, W - 40, H - 60), 24, fill=DEEP)
    d.text((PX + 72, H - 138), "O CONVITE NO TEXTO DO POST", font=B(28), fill=GOLD, anchor="lm")
    d.text((PX + 72, H - 94), cta, font=fit(d, cta, B, 40, W - PX - 144), fill=WHITE, anchor="lm")
    d.rounded_rectangle((80, 70, 80 + d.textlength(stage, font=B(34)) + 48, 124), 27, fill=scol)
    d.text((104, 97), stage, font=B(34), fill=WHITE if scol != GOLD else NAVY, anchor="lm")
    y = para(d, 80, 150, title, O(68), NAVY, TW, 80) + 36
    d.text((80, y), "POR QUE ASSIM", font=B(40), fill=PET); y = para(d, 80, y + 56, why, R(38), INK, TW, 46) + 40
    d.text((80, y), "QUE IMPACTO CAUSA", font=B(40), fill=PET); y = dots(d, 80, y + 58, impact, R(38), INK, TW, 46, 20)
    d.rounded_rectangle((80, H - 170, PX - 50, H - 60), 24, fill=SOFT)
    d.text((108, H - 138), "DA SUA PARTE", font=B(28), fill=GREY, anchor="lm")
    d.text((108, H - 94), part, font=fit(d, part, B, 38, PX - 50 - 80 - 56), fill=NAVY, anchor="lm")
    assert y < H - 180, (title, y)
    pages.append(im)

# ---------- 1 capa ----------
im = cover(art("carrossel-mapa-02"), W, H, .5, .62).filter(ImageFilter.GaussianBlur(7)); im = shade(im, 0, H, 195, 225); d = ImageDraw.Draw(im)
d.rounded_rectangle((100, 170, 100 + d.textlength("@CORRETORFLOYD", font=B(40)) + 60, 240), 35, fill=GOLD); d.text((130, 205), "@CORRETORFLOYD", font=B(40), fill=NAVY, anchor="lm")
d.text((100, 280), "KIT DE CAPTAÇÃO", font=O(150), fill=WHITE)
d.text((100, 480), "DO JAGUARÉ AO VILLA-LOBOS", font=O(90), fill=GOLD)
para(d, 100, 660, "10 mídias pro seu Instagram: do primeiro vídeo até a conversa no direct.", R(56), WHITE, 1150, 68)
x = 100
for t in ("3 REELS", "2 CARROSSÉIS", "2 FOTOS", "3 STORIES"):
    w = d.textlength(t, font=B(40)) + 60
    d.rounded_rectangle((x, 880, x + w, 950), 35, outline=WHITE, width=3); d.text((x + w / 2, 915), t, font=B(40), fill=WHITE, anchor="mm"); x += w + 24
d.text((100, 1010), "9 já estão prontas. Falta 1 foto sua.", font=B(46), fill=GOLD)
pages.append(im)

# ---------- 2 o caminho ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 60), "O CAMINHO ATÉ A PROPOSTA", font=O(90), fill=NAVY)
d.text((80, 190), "Nenhum prédio citado: o mesmo material serve pra todas as suas opções da região.", font=R(44), fill=GREY)
d.rounded_rectangle((80, 280, W - 80, 420), 30, fill=NAVY)
d.text((W / 2, 350), "“Proposta com R$ 800 de entrada. Me chama que eu te passo o seu cenário.”", font=fit(d, "“Proposta com R$ 800 de entrada. Me chama que eu te passo o seu cenário.”", lambda s: O(s, 500), 52, W - 240), fill=WHITE, anchor="mm")
steps = [("VÊ O SEU POST", "vídeo, carrossel ou foto"), ("COMENTA JAGUARÉ", "ou vota “sim” na enquete"), ("CONVERSA NO DIRECT", "você chama quem levantou a mão"), ("SIMULAÇÃO NA CAIXA", "com a renda da pessoa"), ("PROPOSTA COM R$ 800", "de entrada, e você fecha")]
for i, (t, s) in enumerate(steps):
    x = 80 + i * 324
    d.rounded_rectangle((x, 500, x + 290, 830), 26, fill=WHITE, outline=(222, 216, 204), width=2)
    d.ellipse((x + 105, 530, x + 185, 610), fill=GOLD); d.text((x + 145, 570), str(i + 1), font=O(48), fill=NAVY, anchor="mm")
    para(d, x + 24, 640, t, B(44), NAVY, 250, 48); para(d, x + 24, 748, s, R(30), GREY, 246, 34)
    if i < 4: d.text((x + 307, 665), ">", font=O(70), fill=PET, anchor="mm")
cols = [("3 REELS", PET, "chamam quem nunca te viu"), ("2 CARROSSÉIS + 2 FOTOS", NAVY, "tiram a dúvida de quem ficou curioso"), ("3 STORIES", GOLD, "levam pro seu direct quem já quer")]
for i, (t, c, s) in enumerate(cols):
    x = 80 + i * 540; fg = WHITE if c != GOLD else NAVY
    d.rounded_rectangle((x, 910, x + 510, 1080), 26, fill=c)
    d.text((x + 30, 930), t, font=fit(d, t, O, 52, 450), fill=fg); d.text((x + 30, 1015), s, font=fit(d, s, R, 34, 450), fill=fg)
d.text((80, 1140), "Uma palavra só em tudo: JAGUARÉ. Um destino só: o seu direct.", font=B(42), fill=PET)
pages.append(im)

# ---------- 3 a 5 ----------
group("ATRAIR", PET, "3 REELS PRA QUEM NUNCA TE VIU",
      "É a sua voz e o seu rosto, em vídeos de 15 a 23 segundos. Cada um ataca uma dúvida: o bolso, o apê por dentro e o lugar.",
      ["Chega em gente que ainda não te segue.", "Quem comenta JAGUARÉ já levantou a mão.", "A pessoa chega no direct sabendo o básico."],
      "Nada. Os 3 já estão prontos.",
      [(phone("reel", frame("reel1")), "O PRINCIPAL", "Cabe no meu bolso?"), (phone("reel", frame("reel2")), "TOUR DO DECORADO", "Como é por dentro?"), (phone("reel", frame("reel3")), "PRA INVESTIDOR", "O lugar vale a pena?")],
      "“Comenta JAGUARÉ que eu te mostro as opções.”")
group("CONVENCER", NAVY, "4 POSTS PRA TIRAR A DÚVIDA",
      "Carrossel é o post de arrastar: explica. Foto é uma imagem só: afirma. Juntos, respondem as 4 dúvidas de quem ficou curioso.",
      ["O mapa mostra que você tem opção em vários bairros.", "R$ 800 de entrada traz quem achava que não dava.", "A pessoa chama você pelo nome."],
      "1 foto sua no decorado.",
      [(phone("feed", art("fachada")), "SEU APÊ NA ZONA OESTE", "Quanto eu preciso ter?", "FOTO · 1 IMAGEM"), (phone("feed", missing()), "VOCÊ NO DECORADO", "Quem vai me atender?", "FALTA A SUA FOTO"),
       (phone("feed", art("carrossel-mapa-01"), 5), "O MAPA DA REGIÃO", "Onde fica?", "CARROSSEL · 5 TELAS"), (phone("feed", art("carrossel-planta-01"), 5), "POR DENTRO DO 2 DORMS", "Como é por dentro?", "CARROSSEL · 5 TELAS")],
      "“Comenta JAGUARÉ que eu te passo o seu cenário.”", px=640)
group("CONVERTER", GOLD, "3 STORIES PRA QUEM JÁ QUER",
      "Votar é mais fácil que comentar. O segundo story mostra a entrada de R$ 800. O terceiro manda a pessoa pro seu direct.",
      ["Quem vota SIM é quem você chama primeiro.", "A pessoa vê o número antes de falar com você.", "O caminho termina em conversa no direct."],
      "Postar na ordem e chamar quem votar sim.",
      [(phone("story", art("story-a-enquete")), "1 · A ENQUETE", "Isso é pra mim?"), (phone("story", art("story-b-800")), "2 · R$ 800 DE ENTRADA", "Quanto eu preciso ter?"), (phone("story", art("story-c-direct")), "3 · ME CHAMA NO DIRECT", "O que eu faço agora?")],
      "“Me chama no direct que eu te mostro as opções.”")

# ---------- 6 o pacote ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 60), "O PACOTE", font=O(90), fill=NAVY)
d.text((80, 190), "9 mídias prontas. Falta 1 foto sua pra fechar as 10.", font=R(44), fill=GREY)
d.rounded_rectangle((80, 290, 1000, 940), 30, fill=WHITE, outline=(222, 216, 204), width=2)
d.text((120, 325), "VOCÊ RECEBE", font=B(40), fill=PET); y = 400
for q, t in (("3", "Reels editados, com a sua voz e o seu rosto"), ("2", "carrosséis: o mapa da região e o apê por dentro"), ("2", "fotos: a entrada de R$ 800 e você no decorado"), ("3", "stories prontos pra postar, na ordem")):
    d.ellipse((120, y, 190, y + 70), fill=NAVY); d.text((155, y + 35), q, font=O(40), fill=GOLD, anchor="mm")
    d.text((215, y + 35), t, font=fit(d, t, R, 40, 750), fill=INK, anchor="lm"); y += 92
d.line((120, y + 4, 960, y + 4), fill=(222, 216, 204), width=2)
dots(d, 120, y + 28, ["Nenhum prédio citado: vale pra todas as suas opções.", "Mesma cara em tudo, com o pino Jaguaré."], R(36), INK, 820, 44, 10)
d.rounded_rectangle((1040, 290, W - 80, 940), 30, fill=NAVY)
d.text((1080, 325), "DA SUA PARTE", font=B(40), fill=GOLD)
dots(d, 1080, 410, ["1 foto sua no decorado.", "Postar os stories na ordem: enquete, R$ 800, direct.", "Chamar no direct quem votar sim.", "Responder o direct no mesmo dia."], R(38), WHITE, 560, 46, 30)
d.rounded_rectangle((80, 990, W - 80, 1160), 30, fill=GOLD)
d.text((120, 1040), "PRÓXIMO PASSO", font=B(34), fill=NAVY, anchor="lm")
d.text((120, 1105), "Você me manda a foto e eu fecho as 10.", font=O(56), fill=NAVY, anchor="lm")
pages.append(im)

pages[0].save(OUT, save_all=True, append_images=pages[1:], resolution=150)
for i, p in enumerate(pages): p.resize((877, 620)).save(f"/tmp/fp{i:02d}.png")
print("ok", len(pages))
