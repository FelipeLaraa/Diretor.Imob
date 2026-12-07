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

OUT = "/mnt/c/Users/Felipe/Downloads/Kit-Lancamento-10-Midias-Matheus.pdf"
NAVY, PET, GOLD = (38, 24, 19), (176, 72, 44), (240, 78, 48)
LINE, DEEP, ASKC = (74, 50, 42), (60, 40, 33), (232, 196, 176)
CARD, CREAM, MUTE, DARK = (52, 34, 28), (244, 236, 224), (176, 156, 144), (33, 21, 17)
USER = "matheus"
CAP1, CAP2, CAP3, CTALBL = "Me chama no direct que eu", "te mostro as opções", "Me chama no direct...", "O CONVITE NO FINAL"
F = frame

# ---------- 1 capa ----------
im = cover(F("a01"), W, H, .5, .5).filter(ImageFilter.GaussianBlur(8)); im = shade(im, 0, H, 185, 220); d = ImageDraw.Draw(im)
d.rounded_rectangle((100, 170, 100 + d.textlength("EXEMPLO: CORRETOR MATHEUS", font=B(36)) + 56, 234), 32, fill=GOLD); d.text((128, 202), "EXEMPLO: CORRETOR MATHEUS", font=B(36), fill=WHITE, anchor="lm")
d.text((100, 270), "KIT LANÇAMENTO", font=O(150), fill=WHITE)
d.text((100, 470), "15 DIAS DE CONTEÚDO", font=O(90), fill=GOLD)
para(d, 100, 650, "Você grava 1 vez no decorado. A gente entrega 10 mídias pro seu Instagram.", R(56), WHITE, 1200, 68)
x = 100
for t in ("2 TOUR", "2 STORY", "6 ANIMADOS"):
    w = d.textlength(t, font=B(40)) + 60
    d.rounded_rectangle((x, 870, x + w, 940), 35, outline=WHITE, width=3); d.text((x + w / 2, 905), t, font=B(40), fill=WHITE, anchor="mm"); x += w + 24
pages.append(im)

# ---------- 2 grava 1 vez ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 60), "VOCÊ GRAVA 1 VEZ. RENDE 15 DIAS.", font=O(84), fill=NAVY)
d.text((80, 186), "Uma gravação no decorado vira 10 mídias prontas pra postar.", font=R(44), fill=GREY)
steps = [("VOCÊ GRAVA NO DECORADO", "uma vez só, com o roteiro na mão"), ("A GENTE EDITA 4 VÍDEOS", "2 Tour e 2 Story com você"), ("SUA FALA VIRA ANIMAÇÃO", "4 animados com o que você falou"), ("+ 2 ANIMADOS FIXOS", "a conta que todo cliente precisa ver"), ("10 MÍDIAS EM 15 DIAS", "e o calendário do que postar")]
for i, (t, s) in enumerate(steps):
    x = 80 + i * 324
    d.rounded_rectangle((x, 290, x + 290, 620), 26, fill=WHITE, outline=(222, 216, 204), width=2)
    d.ellipse((x + 105, 320, x + 185, 400), fill=GOLD); d.text((x + 145, 360), str(i + 1), font=O(48), fill=WHITE, anchor="mm")
    para(d, x + 24, 430, t, B(42), NAVY, 250, 46); para(d, x + 24, 540, s, R(30), GREY, 246, 34)
    if i < 4: d.text((x + 307, 455), ">", font=O(70), fill=PET, anchor="mm")
cols = [("2 TOUR", PET, "No feed: você caminhando pelo decorado."), ("2 STORY", NAVY, "Nos Stories: você falando direto, do dia a dia."), ("6 ANIMADOS", GOLD, "No feed: explicam a conta sem você aparecer.")]
for i, (t, c, s) in enumerate(cols):
    x = 80 + i * 540
    d.rounded_rectangle((x, 700, x + 510, 900), 26, fill=c)
    d.text((x + 30, 722), t, font=O(56), fill=WHITE); para(d, x + 30, 812, s, R(34), WHITE, 450, 40)
d.rounded_rectangle((80, 960, W - 80, 1160), 30, fill=NAVY)
d.text((120, 1010), "O ARGUMENTO", font=B(32), fill=GOLD, anchor="lm")
d.text((120, 1085), "Você não compra 10 vídeos soltos. Compra 15 dias planejados.", font=fit(d, "Você não compra 10 vídeos soltos. Compra 15 dias planejados.", O, 52, W - 240), fill=WHITE, anchor="lm")
pages.append(im)

# ---------- 3 a 5 ----------
group("VOCÊ NO DECORADO", PET, "4 VÍDEOS DE UMA GRAVAÇÃO SÓ",
      "No Tour, a pessoa anda pelo apê com você. No Story, você fala direto, como quem manda áudio pra um amigo.",
      ["Chega em gente que ainda não te segue.", "A pessoa conhece o seu rosto antes de te chamar."],
      "Gravar 1 vez no decorado.",
      [(phone("reel", F("m3")), "TOUR 1", "Como é por dentro?", "TOUR · FEED"), (phone("reel", F("m4")), "TOUR 2", "E o condomínio?", "TOUR · FEED"),
       (phone("story", F("m1")), "STORY 1", "Dá pra sair do aluguel?", "STORY · STORIES"), (phone("story", F("m2")), "STORY 2", "Minha renda dá?", "STORY · STORIES")],
      "“Me chama no direct.”", px=640)
group("ANIMADOS", NAVY, "2 ANIMADOS QUE ENTRAM EM TODO KIT",
      "São as duas contas que travam quem paga aluguel: de onde sai o dinheiro da entrada, e por que a parcela troca o aluguel na chave.",
      ["Educa o cliente antes da primeira conversa.", "Funciona pra qualquer empreendimento."],
      "Nada. Já estão prontos.",
      [(phone("reel", F("a01")), "GASTO INVISÍVEL", "De onde eu tiro a entrada?", "FIXO"), (phone("reel", F("a02")), "TROCA, NÃO SOMA", "E o aluguel?", "FIXO")],
      "“Me chama no direct.”")
group("ANIMADOS", GOLD, "4 ANIMADOS DA SUA FALA",
      "O que você falou na gravação vira animação: a mesma mensagem, contada de outro jeito, sem você precisar aparecer de novo.",
      ["Mais 4 posts sem gravar nada a mais.", "A sua mensagem aparece nos fins de semana."],
      "Nada. Sai da sua gravação.",
      [(phone("reel", F("a03")), "JÁ GASTO, CABE?", "Cabe a parcela?", "DA SUA FALA"), (phone("reel", F("a04")), "A CONTA DO DELIVERY", "Pra onde vai?", "DA SUA FALA"),
       (phone("reel", F("a07")), "DINHEIRO PARADO", "Vale esperar?", "DA SUA FALA"), (phone("reel", F("a08")), "PAGO ALUGUEL", "E o aluguel?", "DA SUA FALA")],
      "“Me chama no direct.”", px=640)

# ---------- 6 os 15 dias ----------
# (dia, semana, [(arquivo, tipo, nome)]); lista vazia = folga
CAL = [
 (1, "SEG", [("m1", "STORY", "Story 1")]), (2, "TER", []), (3, "QUA", [("m3", "TOUR", "Tour 1")]), (4, "QUI", []),
 (5, "SEX", [("m3", "REPOST", "Tour 1 de novo")]), (6, "SÁB", [("a01", "ANIM", "Gasto invisível")]), (7, "DOM", [("a02", "ANIM", "Troca, não soma"), ("a03", "ANIM", "Já gasto, cabe?")]),
 (8, "SEG", [("m2", "STORY", "Story 2")]), (9, "TER", []), (10, "QUA", [("m4", "TOUR", "Tour 2")]), (11, "QUI", []),
 (12, "SEX", [("m4", "REPOST", "Tour 2 de novo")]), (13, "SÁB", [("a04", "ANIM", "Conta do delivery"), ("a07", "ANIM", "Dinheiro parado")]), (14, "DOM", [("a08", "ANIM", "Pago aluguel")]),
 (15, "SEG", [("m1", "REPOST", "Story 1 de novo")]),
]
COL = {"TOUR": PET, "STORY": (92, 66, 56), "ANIM": GOLD, "REPOST": (70, 130, 190)}
LAB = {"TOUR": "TOUR · FEED", "STORY": "STORY", "ANIM": "ANIMADO", "REPOST": "REPOSTA NO STORY"}
im = Image.new("RGB", (W, H), DARK); d = ImageDraw.Draw(im)
d.text((70, 30), "OS SEUS 15 DIAS", font=O(80), fill=CREAM)
d.text((70, 132), "Durante a semana, você aparece. No sábado e no domingo, os animados seguram o público.", font=R(36), fill=MUTE)
cw, gx, gy, x0, y0, ch = 220, 14, 14, 70, 196, 330
for k, (n, wd, items) in enumerate(CAL):
    r, c = divmod(k, 7); x = x0 + c * (cw + gx); y = y0 + r * (ch + gy); wkend = wd in ("SÁB", "DOM")
    d.rounded_rectangle((x, y, x + cw, y + ch), 18, fill=(62, 40, 33) if wkend else CARD)
    d.text((x + 14, y + 8), wd, font=O(38), fill=GOLD if wkend else CREAM)
    d.text((x + cw - 14, y + 16), f"DIA {n}", font=B(24), fill=MUTE, anchor="ra")
    if not items:
        d.rounded_rectangle((x + 14, y + 66, x + cw - 14, y + ch - 14), 14, outline=(92, 66, 56), width=2)
        center(d, x + cw / 2, y + 140, "FOLGA", B(34), MUTE, cw - 40, 38); center(d, x + cw / 2, y + 186, "responde o direct", R(26), MUTE, cw - 40, 30)
        continue
    nI = len(items); tw_ = (cw - 28 - (nI - 1) * 8) // nI; th = 200
    for j, (src, kind, name) in enumerate(items):
        tx = x + 14 + j * (tw_ + 8)
        t = ImageOps.fit(F(src), (tw_, th), Image.LANCZOS, centering=(.5, .3))
        if kind == "REPOST": t = Image.blend(t, Image.new("RGB", t.size, DARK), .35)
        m = Image.new("L", t.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, t.width - 1, t.height - 1), 12, fill=255); im.paste(t, (tx, y + 62), m)
    lab = LAB[items[0][1]] if nI == 1 else "2 ANIMADOS"
    lw = d.textlength(lab, font=B(20)) + 18
    d.rounded_rectangle((x + 20, y + 70, x + 20 + lw, y + 98), 14, fill=COL[items[0][1]]); d.text((x + 29, y + 84), lab, font=B(20), fill=WHITE, anchor="lm")
    name = " + ".join(i[2] for i in items) if nI > 1 else items[0][2]
    yy = y + 270
    for l in wrap(d, name.upper(), B(24), cw - 28)[:2]: d.text((x + 14, yy), l, font=B(24), fill=CREAM); yy += 26
# legenda no espaco que sobra da 3a fileira
lx = x0 + 1 * (cw + gx); ly = y0 + 2 * (ch + gy)
d.rounded_rectangle((lx, ly, x0 + 7 * (cw + gx) - gx, ly + ch), 18, fill=CARD)
d.text((lx + 30, ly + 24), "COMO A QUINZENA FUNCIONA", font=B(34), fill=GOLD)
rules = [(STORYC := (92, 66, 56), "SEGUNDA", "Story: você falando direto, abre a semana."), (PET, "QUARTA", "Tour: o apê por dentro, com você."),
         ((70, 130, 190), "SEXTA", "O Tour volta no Story: quem entra no fim de semana já te vê."), (GOLD, "SÁB E DOM", "Animados: o público mais no celular, e você não precisa aparecer."),
         ((92, 66, 56), "TERÇA E QUINTA", "Folga de post: dia de responder o direct.")]
yy = ly + 80
for col, k, t in rules:
    d.ellipse((lx + 30, yy + 8, lx + 50, yy + 28), fill=col)
    d.text((lx + 64, yy), k, font=B(28), fill=CREAM); d.text((lx + 64 + d.textlength(k + "  ", font=B(28)), yy), t, font=R(28), fill=MUTE); yy += 44
pages.append(im)

# ---------- 7 o pacote ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 60), "O PACOTE", font=O(90), fill=NAVY)
d.text((80, 190), "10 mídias, 1 gravação, 15 dias planejados.", font=R(44), fill=GREY)
d.rounded_rectangle((80, 290, 1000, 940), 30, fill=WHITE, outline=(222, 216, 204), width=2)
d.text((120, 325), "VOCÊ RECEBE", font=B(40), fill=PET); y = 410
for q, t in (("2", "Tour: você caminhando pelo decorado"), ("2", "Story: você falando direto, pros Stories"), ("6", "animados: 2 fixos e 4 da sua fala")):
    d.ellipse((120, y, 190, y + 70), fill=NAVY); d.text((155, y + 35), q, font=O(40), fill=GOLD, anchor="mm")
    d.text((215, y + 35), t, font=fit(d, t, R, 40, 750), fill=INK, anchor="lm"); y += 100
d.line((120, y + 4, 960, y + 4), fill=(222, 216, 204), width=2)
dots(d, 120, y + 30, ["O calendário de 15 dias: o que postar em cada dia.", "Tudo com a mesma cara, pra parecer um perfil só."], R(36), INK, 820, 44, 12)
d.rounded_rectangle((1040, 290, W - 80, 940), 30, fill=NAVY)
d.text((1080, 325), "INVESTIMENTO", font=B(40), fill=GOLD)
d.text((1080, 400), "R$ 1.300", font=O(130), fill=WHITE)
d.text((1080, 585), "o kit com as 10 mídias", font=R(38), fill=CREAM)
d.line((1080, 650, W - 120, 650), fill=LINE, width=2)
d.text((1080, 680), "DA SUA PARTE", font=B(34), fill=GOLD)
dots(d, 1080, 740, ["Gravar 1 vez no decorado.", "Postar na ordem e responder o direct."], R(36), WHITE, 560, 44, 14)
d.rounded_rectangle((80, 990, W - 80, 1160), 30, fill=GOLD)
d.text((120, 1040), "PRÓXIMO PASSO", font=B(34), fill=WHITE, anchor="lm")
d.text((120, 1105), "Você escolhe o dia e a gente marca a gravação.", font=O(56), fill=WHITE, anchor="lm")
pages.append(im)

pages[0].save(OUT, save_all=True, append_images=pages[1:], resolution=150)
for i, p in enumerate(pages): p.resize((877, 620)).save(f"/tmp/kn{i:02d}.png")
print("ok", len(pages))
