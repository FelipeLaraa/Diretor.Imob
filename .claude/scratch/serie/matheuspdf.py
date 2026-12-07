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
        d.text((20, y + 54), USER, font=B(26), fill=INK); d.text((20 + d.textlength(USER + " ", font=B(26)), y + 54), CAP3, font=R(26), fill=GREY)
    else:
        scr.paste((18, 18, 22), (0, 0, SW, SH)); s2 = src.resize((SW, int(SW * src.height / src.width)), Image.LANCZOS); scr.paste(s2, (0, (SH - s2.height) // 2))
        if kind == "reel":
            scr = shade(scr, SH - 260, SH, 0, 170); d = ImageDraw.Draw(scr)
            for i in range(4): d.ellipse((SW - 56, 520 + i * 90, SW - 20, 556 + i * 90), outline=WHITE, width=3)
            d.ellipse((20, SH - 150, 60, SH - 110), fill=PET); d.text((72, SH - 130), USER, font=B(28), fill=WHITE, anchor="lm")
            d.text((20, SH - 90), CAP1, font=R(26), fill=WHITE); d.text((20, SH - 60), CAP2, font=R(26), fill=WHITE)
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
        center(d, cx, y, "“" + ask + "”", R(30), ASKC, pw, 36)
    d.rounded_rectangle((PX + 40, H - 170, W - 40, H - 60), 24, fill=DEEP)
    d.text((PX + 72, H - 138), CTALBL, font=B(28), fill=GOLD, anchor="lm")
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

OUT = "/mnt/c/Users/Felipe/Downloads/Matheus-Kit-Captacao.pdf"
NAVY, PET, GOLD = (38, 24, 19), (176, 72, 44), (240, 78, 48)
LINE, DEEP, ASKC = (74, 50, 42), (60, 40, 33), (232, 196, 176)
CARD, CREAM, MUTE = (52, 34, 28), (244, 236, 224), (176, 156, 144)
USER = "matheus"
import os
_art = art
art = lambda n: Image.open(f"{E}/sem-valor/{n}.png").convert("RGB") if os.path.exists(f"{E}/sem-valor/{n}.png") else _art(n)
CAP1, CAP2, CAP3, CTALBL = "Me chama no direct que eu", "te mostro as opções", "Me chama no direct...", "O CONVITE NO FINAL"

# ---------- 1 capa ----------
im = cover(art("06-mapa-barra-funda"), W, H, .5, .6).filter(ImageFilter.GaussianBlur(7)); im = shade(im, 0, H, 170, 215); d = ImageDraw.Draw(im)
d.text((100, 230), "KIT DE CAPTAÇÃO", font=O(150), fill=WHITE)
d.text((100, 430), "BARRA FUNDA E VILLA-LOBOS", font=O(90), fill=GOLD)
para(d, 100, 610, "12 dias de postagem pro seu Instagram: do primeiro vídeo até a conversa no direct.", R(56), WHITE, 1150, 68)
x = 100
for t in ("4 REELS", "2 CARROSSÉIS", "7 STORIES"):
    w = d.textlength(t, font=B(40)) + 60
    d.rounded_rectangle((x, 830, x + w, 900), 35, outline=WHITE, width=3); d.text((x + w / 2, 865), t, font=B(40), fill=WHITE, anchor="mm"); x += w + 24
d.text((100, 960), "As 13 peças já estão prontas. Você só posta.", font=B(46), fill=GOLD)
pages.append(im)

# ---------- 2 os 12 dias ----------
def pic(src): return frame(src) if src.startswith("reel") else art(src)
DAYS = [
 (1, "FEED · REEL", ["reel1"], "Cansado de pagar aluguel?", "Reel 1"),
 (2, "STORY", ["01-entrada"], "Sai do aluguel: a entrada", "Escreve o valor e cola a enquete"),
 (3, "FEED · CARROSSEL", ["posts/postA-1"], "Barra Funda: a entrada", "Escreve o valor. 3 fotos, na ordem"),
 (4, "STORY", ["02-parcela"], "Parcela que cabe no bolso", "Escreve os 2 valores e posta"),
 (5, "FEED · REEL", ["reel2"], "Ganho 4.700, consigo?", "Reel 2"),
 (6, "STORY", ["04-ate-3-pessoas"], "Junta até 3 pessoas na renda", "Cola a caixinha “Sua renda dá?”"),
 (7, "FEED · REEL", ["reel4"], "Barra Funda pagando barato", "Reel 4"),
 (8, "2 STORIES", ["03-caixa", "06-mapa-barra-funda"], "100% financiado + perto de tudo", "Escreve o valor nos 2. Um depois do outro"),
 (9, "FEED · REEL", ["reel3"], "Do lado do Villa-Lobos", "Reel 3"),
 (10, "STORY", ["06b-mapa-villa-lobos"], "Villa-Lobos: a entrada", "Escreve o valor e posta"),
 (11, "FEED · CARROSSEL", ["posts/postB-1"], "Villa-Lobos: a entrada", "Escreve o valor. 3 fotos, na ordem"),
 (12, "STORY", ["05-lazer"], "Condomínio completo", "Depois, reposta o Reel do dia 1"),
]
im = Image.new("RGB", (W, H), (33, 21, 17)); d = ImageDraw.Draw(im)
d.text((70, 36), "12 DIAS ATÉ A PROPOSTA", font=O(84), fill=CREAM)
d.text((70, 146), "Uma peça por dia: feed num dia, story no outro. No bloco liso, você escreve o valor do dia.", font=R(38), fill=MUTE)
cw, ch, gx, gy, x0, y0 = 254, 478, 18, 20, 70, 216
for i, (n, where, files, name, todo) in enumerate(DAYS):
    x = x0 + (i % 6) * (cw + gx); y = y0 + (i // 6) * (ch + gy); feed = where.startswith("FEED")
    d.rounded_rectangle((x, y, x + cw, y + ch), 20, fill=CARD)
    d.text((x + 16, y + 4), str(n), font=O(52), fill=GOLD if feed else CREAM)
    tw = d.textlength(where, font=B(22)) + 24
    d.rounded_rectangle((x + cw - tw - 12, y + 22, x + cw - 12, y + 56), 17, fill=GOLD if feed else (92, 66, 56)); d.text((x + cw - 12 - tw / 2, y + 39), where, font=B(22), fill=CREAM, anchor="mm")
    tw_, th, ty = cw - 32, 250, y + 86
    if len(files) == 1: boxes = [(ImageOps.fit(pic(files[0]), (tw_, th), Image.LANCZOS, centering=(.5, .04)), x + 16)]
    else:
        w2 = (tw_ - 8) // 2; boxes = [(ImageOps.fit(pic(f), (w2, th), Image.LANCZOS, centering=(.5, .04)), x + 16 + j * (w2 + 8)) for j, f in enumerate(files)]
    for t, tx in boxes:
        m = Image.new("L", t.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, t.width - 1, t.height - 1), 14, fill=255); im.paste(t, (tx, ty), m)
    yy = ty + th + 12
    for l in wrap(d, name.upper(), B(27), cw - 32)[:2]: d.text((x + 16, yy), l, font=B(27), fill=CREAM); yy += 30
    yy = y + ch - 62
    for l in wrap(d, todo, R(23), cw - 32)[:2]: d.text((x + 16, yy), l, font=R(23), fill=MUTE); yy += 25
pages.append(im)

# ---------- 3 a 5 ----------
group("ATRAIR", PET, "4 REELS PRA QUEM NUNCA TE VIU",
      "É a sua voz e o seu rosto. Você responde a pergunta que o cliente faz: “ganho 4.700, consigo?”",
      ["Chega em gente que ainda não te segue.", "A piada do cachorro e do gato é o que a pessoa manda pra alguém.", "Quem chama no direct já sabe o básico."],
      "Nada. Os 4 já estão prontos.",
      [(phone("reel", frame("reel1")), "CANSADO DO ALUGUEL?", "Dá pra sair do aluguel?"), (phone("reel", frame("reel2")), "GANHO 4.700, CONSIGO?", "Minha renda dá?"),
       (phone("reel", frame("reel4")), "BARRA FUNDA", "Quanto eu preciso ter?"), (phone("reel", frame("reel3")), "VILLA-LOBOS", "E do lado do parque?")],
      "“Me chama no direct.”", px=640)
group("CONVENCER", NAVY, "2 CARROSSÉIS, UM POR PRODUTO",
      "Cada carrossel fecha um produto em 3 fotos, sempre na mesma ordem: o mapa, o decorado com os números e o seu rosto com o convite.",
      ["A pessoa entende onde é, quanto é e quem atende, sem você digitar.", "É o post que ela salva e manda pra quem vai morar junto."],
      "Escrever o valor e postar as 3 fotos.",
      [(phone("feed", art("posts/postA-1"), 3), "BARRA FUNDA", "Onde é e quanto é?", "CARROSSEL · 3 FOTOS"), (phone("feed", art("posts/postB-1"), 3), "VILLA-LOBOS", "E do lado do parque?", "CARROSSEL · 3 FOTOS")],
      "“Me chama no direct.”")
group("CONVERTER", GOLD, "7 STORIES PRA QUEM JÁ QUER",
      "Cada story responde uma dúvida só, em uma tela. Aqui estão 4 dos 7. Os outros são o 100% financiado e os dois mapas.",
      ["A enquete e a caixinha mostram quem você chama primeiro.", "O valor é você que escreve: sempre o número do dia."],
      "Escrever o valor e postar no dia.",
      [(phone("story", art("01-entrada")), "A ENTRADA", "Quanto eu preciso ter?"), (phone("story", art("02-parcela")), "A PARCELA", "E por mês?"),
       (phone("story", art("04-ate-3-pessoas")), "ATÉ 3 NA RENDA", "Minha renda dá?"), (phone("story", art("05-lazer")), "O CONDOMÍNIO", "O que tem lá?")],
      "“Me chama no direct.”", px=640)

# ---------- 6 o pacote ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 60), "O PACOTE", font=O(90), fill=NAVY)
d.text((80, 190), "13 peças prontas e a ordem de postar. Você só posta.", font=R(44), fill=GREY)
d.rounded_rectangle((80, 290, 1000, 940), 30, fill=WHITE, outline=(222, 216, 204), width=2)
d.text((120, 325), "VOCÊ RECEBE", font=B(40), fill=PET); y = 410
for q, t in (("4", "Reels editados, com a sua voz e o seu rosto"), ("2", "carrosséis de 3 fotos: Barra Funda e Villa-Lobos"), ("7", "stories prontos, um pra cada dúvida")):
    d.ellipse((120, y, 190, y + 70), fill=NAVY); d.text((155, y + 35), q, font=O(40), fill=GOLD, anchor="mm")
    d.text((215, y + 35), t, font=fit(d, t, R, 40, 750), fill=INK, anchor="lm"); y += 100
d.line((120, y + 4, 960, y + 4), fill=(222, 216, 204), width=2)
dots(d, 120, y + 30, ["O cronograma de 12 dias: o que postar em cada dia.", "Nenhum prédio citado: vale pra todas as suas opções.", "Tudo com a mesma cara, pra parecer um perfil só."], R(36), INK, 820, 44, 12)
d.rounded_rectangle((1040, 290, W - 80, 940), 30, fill=NAVY)
d.text((1080, 325), "DA SUA PARTE", font=B(40), fill=GOLD)
dots(d, 1080, 410, ["Postar 1 peça por dia, na ordem.", "Escrever o valor no bloco liso, em branco, com a letra “Strong” do Instagram.", "Colar a enquete no dia 2 e a caixinha no dia 6.", "Chamar quem votar sim e responder o direct no mesmo dia."], R(38), WHITE, 560, 46, 30)
d.rounded_rectangle((80, 990, W - 80, 1160), 30, fill=GOLD)
d.text((120, 1040), "PRÓXIMO PASSO", font=B(34), fill=NAVY, anchor="lm")
d.text((120, 1105), "Dia 1: posta o Reel do aluguel.", font=O(56), fill=NAVY, anchor="lm")
pages.append(im)

pages[1].save("/mnt/c/Users/Felipe/Downloads/Matheus/00-como-postar.png")
pages[0].save(OUT, save_all=True, append_images=pages[1:], resolution=150)
for i, p in enumerate(pages): p.resize((877, 620)).save(f"/tmp/mp{i:02d}.png")
print("ok", len(pages))
