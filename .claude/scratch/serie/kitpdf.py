import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
FD, K = sys.argv[1], sys.argv[2]
OUT = "/mnt/c/Users/Felipe/Downloads/Atmosfera-Kit-Lancamento.pdf"
W, H = 1754, 1240
NAVY, PET, GOLD, PAPER, GREY, WHITE, INK = (0, 32, 48), (0, 128, 160), (246, 162, 23), (246, 243, 236), (105, 112, 120), (255, 255, 255), (20, 24, 30)
def O(s, w=700):
    f = ImageFont.truetype(FD + "/Oswald.ttf", s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
B = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-ExtraBold.ttf", s)
R = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-Bold.ttf", s)
img = lambda n: Image.open(f"{K}/{n}.png").convert("RGB")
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
    for y in range(y0, y1): od.line((0, y, im.width, y), fill=(0, 20, 30, int(a0 + (a1 - a0) * (y - y0) / max(1, y1 - y0))))
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")

# ---------- telas (conteudo do post) ----------
SW, SH = 470, 1010
def feed_img(kind):  # 1080x1350 desenhado e reduzido
    c = Image.new("RGB", (1080, 1350), NAVY); d = ImageDraw.Draw(c)
    if kind == "planta":
        p = img("planta"); p = p.crop((380, 120, 1220, 860)).resize((960, 846), Image.LANCZOS)
        d.rectangle((0, 0, 1080, 1350), fill=WHITE); c.paste(p, (60, 330))
        d.text((60, 70), "A PLANTA", font=O(110), fill=NAVY); d.text((60, 210), "EXPLICADA · 39 m² · 2 QUARTOS + TERRAÇO", font=B(54), fill=PET)
        for x, y, n in ((300, 600, "1"), (640, 520, "2"), (800, 900, "3")):
            d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=GOLD); d.text((x, y), n, font=O(50), fill=NAVY, anchor="mm")
        d.text((540, 1260), "ARRASTE PRO LADO", font=B(48), fill=GREY, anchor="mm")
    elif kind == "mapa":
        c.paste(cover(img("mapa"), 1080, 1350, .45, .5)); c = shade(c, 600, 1350, 0, 235); d = ImageDraw.Draw(c)
        d.text((60, 60), "PERTO DE TUDO", font=O(120), fill=WHITE)
        y = 820
        for t, m in (("UNIP", "3 MIN"), ("USP", "5 MIN"), ("PARQUE VILLA-LOBOS", "9 MIN")):
            d.rounded_rectangle((60, y, 1020, y + 120), 60, fill=WHITE); d.text((110, y + 60), t, font=B(64), fill=NAVY, anchor="lm")
            d.text((970, y + 60), m, font=O(64), fill=PET, anchor="rm"); y += 150
    elif kind == "preco":
        c.paste(cover(img("fachada"), 1080, 1350, .5, .4)); c = shade(c, 700, 1350, 0, 245); d = ImageDraw.Draw(c)
        d.text((60, 860), "A PARTIR DE", font=B(64), fill=GOLD)
        d.text((60, 920), "R$ 315 MIL", font=O(170), fill=WHITE)
        d.text((60, 1150), "39 m² · 2 QUARTOS · TERRAÇO", font=B(66), fill=WHITE)
    elif kind == "corretor":
        c.paste(cover(img("deco"), 1080, 1350)); f = cover(img("face"), 560, 1000, .5, .3)
        m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 560, 1000), 40, fill=255)
        c.paste(f, (260, 200), m); c = shade(c, 1000, 1350, 0, 220); d = ImageDraw.Draw(c)
        d.rounded_rectangle((300, 160, 780, 240), 40, fill=GOLD); d.text((540, 200), "EXEMPLO · SUA FOTO AQUI", font=B(42), fill=NAVY, anchor="mm")
        d.text((60, 1230), "PRAZER, EU VOU TE ATENDER", font=O(70), fill=WHITE)
    return c.resize((SW, int(SW * 1350 / 1080)), Image.LANCZOS)

def story_img(kind):
    c = Image.new("RGB", (1080, 1920), NAVY)
    if kind == "enquete":
        c.paste(cover(img("fachada"), 1080, 1920).filter(ImageFilter.GaussianBlur(6))); c = shade(c, 0, 1920, 120, 160); d = ImageDraw.Draw(c)
        d.rounded_rectangle((120, 640, 960, 1260), 40, fill=WHITE)
        d.text((540, 760), "VOCÊ PAGA", font=O(100), fill=NAVY, anchor="mm"); d.text((540, 880), "ALUGUEL?", font=O(100), fill=NAVY, anchor="mm")
        for i, t in enumerate(("SIM", "NÃO")):
            x = 180 + i * 370; d.rounded_rectangle((x, 1010, x + 350, 1180), 30, fill=(236, 240, 244)); d.text((x + 175, 1095), t, font=O(80), fill=PET, anchor="mm")
    elif kind == "caixinha":
        c.paste(cover(img("deco"), 1080, 1920)); c = shade(c, 0, 1920, 90, 140); d = ImageDraw.Draw(c)
        d.rounded_rectangle((140, 700, 940, 1180), 40, fill=WHITE); d.rounded_rectangle((140, 700, 940, 900), 40, fill=PET); d.rectangle((140, 860, 940, 900), fill=PET)
        d.text((540, 800), "PERGUNTA QUALQUER COISA", font=B(64), fill=WHITE, anchor="mm")
        d.text((540, 960), "sobre o Atmosfera", font=B(54), fill=NAVY, anchor="mm")
        d.rounded_rectangle((200, 1030, 880, 1130), 24, fill=(236, 240, 244)); d.text((540, 1080), "Escreva aqui...", font=R(48), fill=GREY, anchor="mm")
    elif kind == "visita":
        c.paste(cover(img("piscina"), 1080, 1920, .3, .5)); c = shade(c, 700, 1920, 0, 230); d = ImageDraw.Draw(c)
        d.text((540, 1180), "VEM VER", font=O(150), fill=WHITE, anchor="mm"); d.text((540, 1340), "O DECORADO", font=O(110), fill=GOLD, anchor="mm")
        d.rounded_rectangle((220, 1480, 860, 1610), 65, fill=WHITE); d.text((540, 1545), "AGENDAR NO WHATSAPP", font=B(56), fill=NAVY, anchor="mm")
    return c

def phone(kind, src, n=0):
    ph = Image.new("RGBA", (SW + 40, SH + 40), (0, 0, 0, 0)); pd = ImageDraw.Draw(ph)
    pd.rounded_rectangle((0, 0, SW + 39, SH + 39), 70, fill=(18, 18, 22))
    scr = Image.new("RGB", (SW, SH), WHITE); d = ImageDraw.Draw(scr)
    if kind == "feed":
        d.ellipse((18, 62, 66, 110), fill=PET); d.text((80, 86), "seucorretor", font=B(30), fill=INK, anchor="lm")
        d.text((SW - 24, 86), "•••", font=B(28), fill=INK, anchor="rm")
        scr.paste(src, (0, 130)); y = 130 + src.height + 16
        for i in range(3): d.ellipse((20 + i * 50, y, 54 + i * 50, y + 34), outline=INK, width=3)
        d.rectangle((SW - 50, y, SW - 22, y + 34), outline=INK, width=3)
        if n:
            d.rounded_rectangle((SW - 96, 146, SW - 16, 190), 22, fill=(20, 24, 30)); d.text((SW - 56, 168), f"1/{n}", font=B(28), fill=WHITE, anchor="mm")
            for i in range(n):
                cx = SW // 2 + 30 + (i - (n - 1) / 2) * 20; d.ellipse((cx - 6, y + 11, cx + 6, y + 23), fill=PET if i == 0 else (200, 204, 210))
        d.text((20, y + 54), "seucorretor", font=B(26), fill=INK); d.text((140, y + 54), "Comenta ATMOSFERA...", font=R(26), fill=GREY)
    else:
        scr.paste(cover(src, SW, SH))
        if kind == "reel":
            scr = shade(scr, SH - 260, SH, 0, 170); d = ImageDraw.Draw(scr)
            for i in range(4): d.ellipse((SW - 56, 520 + i * 90, SW - 20, 556 + i * 90), outline=WHITE, width=3)
            d.ellipse((20, SH - 150, 60, SH - 110), fill=PET); d.text((72, SH - 130), "seucorretor", font=B(28), fill=WHITE, anchor="lm")
            d.text((20, SH - 90), "Comenta ATMOSFERA que eu", font=R(26), fill=WHITE); d.text((20, SH - 60), "faço a sua simulação", font=R(26), fill=WHITE)
        else:
            d = ImageDraw.Draw(scr); d.rounded_rectangle((16, 50, SW - 16, 56), 3, fill=WHITE)
            d.ellipse((18, 70, 58, 110), fill=PET); d.text((70, 90), "seucorretor", font=B(26), fill=WHITE, anchor="lm")
    m = Image.new("L", (SW, SH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, SW - 1, SH - 1), 52, fill=255)
    ph.paste(scr, (20, 20), m); pd.rounded_rectangle((SW / 2 - 50, 34, SW / 2 + 70, 62), 14, fill=(18, 18, 22))
    return ph

SOFT = (232, 226, 214)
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

PX = 770  # onde comeca o painel dos celulares
def group(stage, scol, title, why, impact, part, items, cta, px=770):
    PX = px; TW = PX - 140
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    d.rectangle((PX, 0, W, H), fill=NAVY)
    d.ellipse((1330, -120, 1830, 380), outline=(0, 70, 95), width=3); d.ellipse((PX - 120, 760, PX + 260, 1140), outline=(0, 70, 95), width=3)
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
            y -= 14; tw = d.textlength(tag, font=B(24)) + 32
            d.rounded_rectangle((cx - tw / 2, y, cx + tw / 2, y + 40), 20, fill=GOLD); d.text((cx, y + 20), tag, font=B(24), fill=NAVY, anchor="mm"); y += 50
        d.text((cx, y), nm, font=fit(d, nm, O, 34 if n < 4 else 27, pw), fill=WHITE, anchor="ma"); y += 48
        center(d, cx, y, "“" + ask + "”", R(30), (150, 205, 222), pw, 36)
    d.rounded_rectangle((PX + 40, H - 170, W - 40, H - 60), 24, fill=(0, 56, 78))
    d.text((PX + 72, H - 138), "O CONVITE NO FINAL", font=B(28), fill=GOLD, anchor="lm")
    d.text((PX + 72, H - 94), cta, font=fit(d, cta, B, 40, W - PX - 144), fill=WHITE, anchor="lm")
    # coluna de texto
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
im = cover(img("capa"), W, H); im = shade(im, 0, H, 150, 205); d = ImageDraw.Draw(im)
d.text((100, 270), "KIT LANÇAMENTO", font=O(150), fill=WHITE)
d.text((100, 470), "ATMOSFERA JAGUARÉ", font=O(90), fill=GOLD)
para(d, 100, 650, "10 mídias prontas pro seu Instagram: do primeiro vídeo até a visita no decorado.", R(56), WHITE, 1150, 68)
x = 100
for t in ("3 REELS", "2 CARROSSÉIS", "2 FOTOS", "3 STORIES"):
    w = d.textlength(t, font=B(40)) + 60
    d.rounded_rectangle((x, 880, x + w, 950), 35, outline=WHITE, width=3); d.text((x + w / 2, 915), t, font=B(40), fill=WHITE, anchor="mm"); x += w + 24
pages.append(im)

# ---------- 2 o caminho ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 60), "O CAMINHO ATÉ A VISITA", font=O(90), fill=NAVY)
d.text((80, 190), "Post solto mostra o apê. O kit leva a pessoa até você.", font=R(44), fill=GREY)
d.rounded_rectangle((80, 280, W - 80, 420), 30, fill=NAVY)
d.text((W / 2, 350), "“Seu primeiro apê pode caber no bolso, e eu faço a conta com você.”", font=O(52, 500), fill=WHITE, anchor="mm")
steps = [("VÊ O SEU POST", "vídeo, carrossel ou foto"), ("COMENTA ATMOSFERA", "ou vota “sim” na enquete"), ("RESPONDE 3 PERGUNTAS", "no direct, automático: renda, FGTS e aluguel"), ("CHAMA NO WHATSAPP", "você já sabe quem é"), ("VISITA O DECORADO", "e você fecha")]
for i, (t, s) in enumerate(steps):
    x = 80 + i * 324
    d.rounded_rectangle((x, 500, x + 290, 830), 26, fill=WHITE, outline=(222, 216, 204), width=2)
    d.ellipse((x + 105, 530, x + 185, 610), fill=GOLD); d.text((x + 145, 570), str(i + 1), font=O(48), fill=NAVY, anchor="mm")
    para(d, x + 24, 640, t, B(44), NAVY, 250, 48); para(d, x + 24, 748, s, R(30), GREY, 246, 34)
    if i < 4: d.text((x + 307, 665), ">", font=O(70), fill=PET, anchor="mm")
cols = [("3 REELS", PET, "chamam quem nunca te viu"), ("2 CARROSSÉIS + 2 FOTOS", NAVY, "tiram a dúvida de quem ficou curioso"), ("3 STORIES", GOLD, "levam pro seu WhatsApp quem já quer")]
for i, (t, c, s) in enumerate(cols):
    x = 80 + i * 540; fg = WHITE if c != GOLD else NAVY
    d.rounded_rectangle((x, 910, x + 510, 1080), 26, fill=c)
    d.text((x + 30, 930), t, font=fit(d, t, O, 52, 450), fill=fg); d.text((x + 30, 1015), s, font=fit(d, s, R, 34, 450), fill=fg)
d.text((80, 1140), "Uma palavra só em tudo: ATMOSFERA. Um destino só: o seu WhatsApp.", font=B(42), fill=PET)
pages.append(im)

# ---------- 3 a 6: os grupos ----------
group("ATRAIR", PET, "3 REELS PRA QUEM NUNCA TE VIU",
      "Cada vídeo responde uma dúvida de quem paga aluguel. E você aparece no começo e no fim: a pessoa conhece o seu rosto antes de te chamar.",
      ["Chega em gente que ainda não te segue.", "Quem comenta ATMOSFERA já levantou a mão.", "A pessoa chega no WhatsApp sabendo o básico."],
      "Gravar 1 vídeo (15 min). Dois já estão prontos.",
      [(phone("reel", img("reel1")), "OS 3 ERROS", "Por que eu ainda não comprei?"), (phone("reel", img("reel2")), "TROCA, NÃO SOMA", "Cabe no meu bolso?"), (phone("reel", img("reel3")), "UM DIA MORANDO LÁ", "Eu moraria aqui?")],
      "“Comenta ATMOSFERA que eu faço a sua simulação.”")
group("CONVENCER", NAVY, "4 POSTS PRA TIRAR A DÚVIDA",
      "Carrossel é o post de arrastar: explica. Foto é uma imagem só: afirma. Juntos, respondem as 4 dúvidas de quem ficou curioso.",
      ["A planta é o post que a pessoa salva e manda pra alguém.", "Preço claro traz quem cabe no valor.", "A pessoa chama você pelo nome."],
      "1 foto no decorado e confirmar o preço.",
      [(phone("feed", feed_img("preco")), "FACHADA + PREÇO", "Quanto custa?", "FOTO · 1 IMAGEM"), (phone("feed", feed_img("corretor")), "VOCÊ NO DECORADO", "Quem vai me atender?", "FOTO · 1 IMAGEM"),(phone("feed", feed_img("planta"), 6), "A PLANTA EXPLICADA", "Como é por dentro?", "CARROSSEL · 6 TELAS"), (phone("feed", feed_img("mapa"), 5), "PERTO DE TUDO", "Fica longe?", "CARROSSEL · 5 TELAS")],
      "“Comenta ATMOSFERA que eu calculo a sua parcela.”", px=640)
group("CONVERTER", GOLD, "3 STORIES PRA QUEM JÁ QUER",
      "Votar é mais fácil que comentar. A caixinha deixa a pessoa perguntar sem vergonha. E o último story já leva pro seu WhatsApp, com dia e hora.",
      ["Quem vota SIM recebe as 3 perguntas no direct.", "Uma dúvida respondida em público serve pra todo mundo.", "O caminho termina em visita marcada."],
      "Postar os modelos e passar seus horários.",
      [(phone("story", story_img("enquete")), "ENQUETE", "Isso é pra mim?"), (phone("story", story_img("caixinha")), "CAIXINHA DE DÚVIDAS", "E se eu tiver uma dúvida?"), (phone("story", story_img("visita")), "AGENDE SUA VISITA", "Como eu vejo de perto?")],
      "“Vem ver o decorado. Agenda no meu WhatsApp.”")

# ---------- 7 o pacote ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 60), "O PACOTE", font=O(90), fill=NAVY)
d.text((80, 190), "Você grava 15 minutos e tira 1 foto. O resto chega pronto.", font=R(44), fill=GREY)
d.rounded_rectangle((80, 290, 1000, 940), 30, fill=WHITE, outline=(222, 216, 204), width=2)
d.text((120, 325), "VOCÊ RECEBE", font=B(40), fill=PET); y = 400
for q, t in (("3", "Reels editados, com legenda e animação"), ("2", "carrosséis: a planta e o mapa"), ("2", "fotos: fachada com preço e você no decorado"), ("3", "stories prontos pra postar")):
    d.ellipse((120, y, 190, y + 70), fill=NAVY); d.text((155, y + 35), q, font=O(40), fill=GOLD, anchor="mm")
    d.text((215, y + 35), t, font=R(40), fill=INK, anchor="lm"); y += 92
d.line((120, y + 4, 960, y + 4), fill=(222, 216, 204), width=2)
dots(d, 120, y + 28, ["Mensagens prontas pro direct e pro WhatsApp.", "Calendário de 2 semanas: o que postar em cada dia."], R(36), INK, 820, 44, 10)
d.rounded_rectangle((1040, 290, W - 80, 940), 30, fill=NAVY)
d.text((1080, 325), "DA SUA PARTE", font=B(40), fill=GOLD)
dots(d, 1080, 410, ["Gravar 1 vídeo com o roteiro pronto: 15 minutos.", "1 foto sua no decorado.", "Seus horários de visita.", "Responder direct e WhatsApp no mesmo dia."], R(38), WHITE, 560, 46, 30)
d.rounded_rectangle((80, 990, W - 80, 1160), 30, fill=GOLD)
d.text((120, 1040), "PRÓXIMO PASSO", font=B(34), fill=NAVY, anchor="lm")
d.text((120, 1105), "Você dá o ok e eu marco a sua gravação.", font=O(56), fill=NAVY, anchor="lm")
pages.append(im)

pages[0].save(OUT, save_all=True, append_images=pages[1:], resolution=150)
for i, p in enumerate(pages): p.resize((877, 620)).save(f"/tmp/kp{i:02d}.png")
print("ok", len(pages))
