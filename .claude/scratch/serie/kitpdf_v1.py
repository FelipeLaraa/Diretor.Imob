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

def phone(kind, src):
    ph = Image.new("RGBA", (SW + 40, SH + 40), (0, 0, 0, 0)); pd = ImageDraw.Draw(ph)
    pd.rounded_rectangle((0, 0, SW + 39, SH + 39), 70, fill=(18, 18, 22))
    scr = Image.new("RGB", (SW, SH), WHITE); d = ImageDraw.Draw(scr)
    if kind == "feed":
        d.ellipse((18, 62, 66, 110), fill=PET); d.text((80, 86), "seucorretor", font=B(30), fill=INK, anchor="lm")
        d.text((SW - 24, 86), "•••", font=B(28), fill=INK, anchor="rm")
        scr.paste(src, (0, 130)); y = 130 + src.height + 16
        for i in range(3): d.ellipse((20 + i * 50, y, 54 + i * 50, y + 34), outline=INK, width=3)
        d.rectangle((SW - 50, y, SW - 22, y + 34), outline=INK, width=3)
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

def slide(n, stage, scol, title, asks, rows, status, ph):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    d.rectangle((1150, 0, W, H), fill=NAVY)
    d.ellipse((1260, 140, 1700, 580), outline=PET, width=3); d.ellipse((1180, 700, 1520, 1040), outline=(0, 70, 95), width=3)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); sd.rounded_rectangle((1220, 115, 1220 + SW + 40, 115 + SH + 40), 70, fill=(0, 0, 0, 140))
    sh = sh.filter(ImageFilter.GaussianBlur(24)); im = Image.alpha_composite(im.convert("RGBA"), sh)
    im.alpha_composite(ph, (1200, 95)); im = im.convert("RGB"); d = ImageDraw.Draw(im)
    d.text((80, 70), f"{n:02d}", font=O(90), fill=GOLD)
    d.rounded_rectangle((210, 92, 210 + d.textlength(stage, font=B(36)) + 50, 148), 28, fill=scol)
    d.text((235, 120), stage, font=B(36), fill=WHITE if scol != GOLD else NAVY, anchor="lm")
    y = para(d, 80, 190, title, O(76), NAVY, 1000, 92) + 30
    d.text((80, y), "RESPONDE: " + asks, font=B(42), fill=PET); y += 80
    for k, v in rows:
        d.text((80, y), k, font=B(30), fill=GREY); y = para(d, 330, y - 4, v, R(36), INK, 760, 44) + 22
        d.line((80, y - 10, 1090, y - 10), fill=(222, 216, 204), width=2)
    ok = status.startswith("PRONTO")
    d.rounded_rectangle((80, H - 150, 1090, H - 80), 20, fill=(222, 240, 226) if ok else (253, 236, 206))
    d.text((110, H - 115), status, font=B(36), fill=(30, 110, 60) if ok else (150, 90, 0), anchor="lm")
    d.text((80, H - 50), "KIT LANÇAMENTO · ATMOSFERA JAGUARÉ · protótipo v1", font=R(24), fill=GREY)
    pages.append(im)

# ---------- capa ----------
im = cover(img("capa"), W, H); im = shade(im, 0, H, 150, 200); d = ImageDraw.Draw(im)
d.text((100, 300), "KIT LANÇAMENTO", font=O(150), fill=WHITE)
d.text((100, 500), "ATMOSFERA JAGUARÉ", font=O(90), fill=GOLD)
para(d, 100, 680, "10 materiais prontos pro seu perfil + o caminho do comentário até a visita no decorado.", R(54), WHITE, 1100, 66)
d.text((100, H - 120), "Protótipo v1 · piloto · novembro 2026", font=R(38), fill=(190, 200, 210))
pages.append(im)

# ---------- como funciona ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 70), "COMO FUNCIONA", font=O(90), fill=NAVY)
d.rounded_rectangle((80, 210, W - 80, 360), 30, fill=NAVY)
d.text((W / 2, 285), "“Seu primeiro apê pode caber no bolso, e eu faço a conta com você.”", font=O(52, 500), fill=WHITE, anchor="mm")
steps = [("VÊ O POST", "Reels, carrosséis e fotos"), ("COMENTA ATMOSFERA", "ou vota “sim” na enquete"), ("RECEBE 3 PERGUNTAS", "renda · FGTS · aluguel"), ("CHAMA NO WHATSAPP", "já qualificado"), ("VISITA O DECORADO", "e você fecha")]
for i, (t, s) in enumerate(steps):
    x = 80 + i * 324
    d.rounded_rectangle((x, 470, x + 290, 800), 26, fill=WHITE, outline=(222, 216, 204), width=2)
    d.ellipse((x + 105, 500, x + 185, 580), fill=GOLD); d.text((x + 145, 540), str(i + 1), font=O(48), fill=NAVY, anchor="mm")
    para(d, x + 24, 610, t, B(44), NAVY, 250, 48); para(d, x + 24, 735, s, R(32), GREY, 250, 38)
    if i < 4: d.text((x + 307, 635), ">", font=O(70), fill=PET, anchor="mm")
cols = [("ATRAIR", PET, "3 Reels: quem nunca te viu"), ("CONVENCER", NAVY, "2 carrosséis + 2 fotos: curiosos"), ("CONVERTER", GOLD, "3 stories: quem quer comprar")]
for i, (t, c, s) in enumerate(cols):
    x = 80 + i * 540
    d.rounded_rectangle((x, 900, x + 510, 1080), 26, fill=c)
    d.text((x + 30, 925), t, font=O(56), fill=WHITE if c != GOLD else NAVY); para(d, x + 30, 1010, s, R(34), WHITE if c != GOLD else NAVY, 460, 40)
d.text((80, 1150), "Uma palavra só em tudo: ATMOSFERA. Um destino só: o seu WhatsApp.", font=B(42), fill=PET)
pages.append(im)

# ---------- 10 entregaveis ----------
CTA = "“Comenta ATMOSFERA que eu faço a sua simulação, de graça.”"
slide(1, "ATRAIR", PET, "REEL 1 · OS 3 ERROS DE QUEM PAGA ALUGUEL", "Por que eu ainda não comprei?",
      [("FORMATO", "Reel 9:16 · ~60s · você em tela cheia no começo e no fim, moldura no meio"),
       ("GANCHO", "“Se você comete esses três erros, vai pagar aluguel pra sempre.”"),
       ("MOSTRA", "entrada parcelada na obra · juro dos programas da Caixa · UNIP 3 min, USP 5, Villa-Lobos 9"),
       ("CTA", CTA), ("VOCÊ FAZ", "nada, só aprovar")], "PRONTO · editado com a sua gravação", phone("reel", img("reel1")))
slide(2, "ATRAIR", PET, "REEL 2 · ALUGUEL + PARCELA: TROCA, NÃO SOMA", "Cabe no meu bolso?",
      [("FORMATO", "Reel 9:16 · ~60s · a conta aparece animada na tela"),
       ("GANCHO", "“A parcela do seu apê pode ficar no lugar do aluguel, não somar com ele.”"),
       ("MOSTRA", "aluguel de hoje × parcela · Minha Casa Minha Vida explicado sem sigla"),
       ("CTA", CTA), ("VOCÊ FAZ", "gravar com a folha de gravação (3 etapas, ~15 min)")], "FALTA GRAVAR · hoje está com voz de IA", phone("reel", img("reel2")))
slide(3, "ATRAIR", PET, "REEL 3 · UM DIA MORANDO NO ATMOSFERA", "Eu moraria lá?",
      [("FORMATO", "Reel 9:16 · ~60s · decorado, metrô e parque com a esfera do logo"),
       ("GANCHO", "“Deixa eu te mostrar como seria um dia morando aqui.”"),
       ("MOSTRA", "acordar com varanda pro verde · metrô · faculdade · fim de tarde no parque"),
       ("CTA", CTA), ("VOCÊ FAZ", "nada, só aprovar")], "PRONTO · editado com a sua gravação", phone("reel", img("reel3")))
slide(4, "CONVENCER", NAVY, "CARROSSEL 1 · A PLANTA EXPLICADA", "Como é por dentro?",
      [("FORMATO", "Carrossel 4:5 · 6 telas"),
       ("TELAS", "1 capa · 2 sala e cozinha · 3 os 2 quartos · 4 o terraço · 5 o condomínio · 6 CTA"),
       ("POR QUÊ", "planta crua confunde; numerada, a pessoa se imagina lá dentro e salva"),
       ("CTA", "“Salva e manda pra quem vai morar com você.”"), ("VOCÊ FAZ", "nada")], "A GENTE FAZ · com a planta do book", phone("feed", feed_img("planta")))
slide(5, "CONVENCER", NAVY, "CARROSSEL 2 · PERTO DE TUDO", "Fica longe?",
      [("FORMATO", "Carrossel 4:5 · 5 telas · mapa no nosso estilo"),
       ("TELAS", "1 capa · 2 faculdades · 3 metrô · 4 parque e mercado · 5 CTA"),
       ("NÚMEROS", "UNIP 3 min · USP 5 min · Parque Villa-Lobos 9 min"),
       ("CTA", "“Comenta ATMOSFERA que eu te mando o mapa completo.”"), ("VOCÊ FAZ", "nada")], "A GENTE FAZ · com o mapa do book", phone("feed", feed_img("mapa")))
slide(6, "CONVENCER", NAVY, "FOTO 1 · FACHADA + PREÇO", "Quanto é?",
      [("FORMATO", "Post 4:5 · 1 imagem"),
       ("TEXTO", "A partir de R$ 315 mil · 39 m² · 2 quartos · terraço"),
       ("POR QUÊ", "preço claro tira a dúvida que faz a pessoa sumir; a parcela fica pro direct"),
       ("CTA", "“Comenta ATMOSFERA que eu calculo a sua parcela.”"), ("VOCÊ FAZ", "confirmar o preço")], "A GENTE FAZ · preço a confirmar", phone("feed", feed_img("preco")))
slide(7, "CONVENCER", NAVY, "FOTO 2 · VOCÊ NO DECORADO", "Quem vai me atender?",
      [("FORMATO", "Post 4:5 · 1 foto sua"),
       ("COMO", "em pé na sala do decorado, de dia, olhando pra câmera, celular em pé"),
       ("POR QUÊ", "gente compra de gente: o rosto que aparece nos vídeos ganha um nome"),
       ("CTA", "“Prazer, eu vou te atender. Me chama no direct.”"), ("VOCÊ FAZ", "tirar a foto (alguém pode tirar pra você)")], "FALTA A FOTO · a gente trata e monta", phone("feed", feed_img("corretor")))
slide(8, "CONVERTER", GOLD, "STORY 1 · ENQUETE “VOCÊ PAGA ALUGUEL?”", "Isso é pra mim?",
      [("FORMATO", "Story 9:16 · enquete Sim / Não"),
       ("DEPOIS", "quem vota SIM recebe a mensagem do direct automático"),
       ("POR QUÊ", "um toque é mais fácil que comentar: separa quem tem a dor"),
       ("QUANDO", "semana 1 e repete na semana 2"), ("VOCÊ FAZ", "postar o modelo pronto")], "A GENTE FAZ · modelo pronto", phone("story", story_img("enquete")))
slide(9, "CONVERTER", GOLD, "STORY 2 · CAIXINHA DE DÚVIDAS", "E se eu tiver uma dúvida?",
      [("FORMATO", "Story 9:16 · caixinha de perguntas"),
       ("DEPOIS", "as perguntas viram 3 stories seus respondendo em 15 segundos cada"),
       ("POR QUÊ", "dúvida respondida em público tira a mesma dúvida de todo mundo"),
       ("QUANDO", "sábado; respostas na terça"), ("VOCÊ FAZ", "gravar as respostas com o celular em pé")], "A GENTE FAZ · modelo pronto", phone("story", story_img("caixinha")))
slide(10, "CONVERTER", GOLD, "STORY 3 · AGENDE SUA VISITA", "Como eu vejo de perto?",
      [("FORMATO", "Story 9:16 · botão de link pro seu WhatsApp"),
       ("TEXTO", "“Vem ver o decorado” + horários livres da semana"),
       ("POR QUÊ", "fecha a esteira: quem já viu os posts só precisa de um dia e uma hora"),
       ("QUANDO", "sexta da semana 2"), ("VOCÊ FAZ", "passar os horários de visita")], "A GENTE FAZ · faltam seus horários", phone("story", story_img("visita")))

# ---------- mensagens + calendario ----------
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
d.text((80, 60), "MENSAGENS PRONTAS", font=O(70), fill=NAVY); d.text((80, 160), "rascunhos · você revisa e manda", font=R(34), fill=GREY)
msgs = [("DIRECT AUTOMÁTICO", "Oi! Que bom que você se interessou pelo Atmosfera. Pra eu fazer a sua simulação, me responde 3 coisas: quanto ganha por mês, se tem FGTS e quanto paga de aluguel hoje?"),
        ("1ª NO WHATSAPP", "Oi, [nome]! Aqui é o [seu nome], do Atmosfera. Fiz a sua conta com o que você me passou. Posso te mostrar os números?"),
        ("2 DIAS DEPOIS", "Oi, [nome]! Ficou alguma dúvida da simulação? Te mando um vídeo do decorado se quiser."),
        ("CONVITE", "Que tal ver o decorado de perto? Tenho [dia] às [hora] ou [dia] às [hora]. Qual fica melhor?")]
y = 230
for t, m in msgs:
    d.text((80, y), t, font=B(36), fill=PET); y += 46
    ls = wrap(d, m, R(32), 720); h = len(ls) * 40 + 36
    d.rounded_rectangle((80, y, 860, y + h), 22, fill=(220, 248, 198)); yy = y + 18
    for l in ls: d.text((110, yy), l, font=R(32), fill=INK); yy += 40
    y += h + 34
d.text((960, 60), "CALENDÁRIO", font=O(70), fill=NAVY); d.text((960, 160), "2 semanas", font=R(34), fill=GREY)
cal = [("SEM 1", [("SEG", "Reel 1 · 3 erros"), ("TER", "Story enquete"), ("QUA", "Carrossel planta"), ("QUI", "Reel 3 · um dia"), ("SEX", "Foto fachada + preço"), ("SÁB", "Story caixinha")]),
       ("SEM 2", [("SEG", "Reel 2 · aluguel + parcela"), ("TER", "Respostas da caixinha"), ("QUA", "Carrossel perto de tudo"), ("QUI", "Foto você no decorado"), ("SEX", "Story agende sua visita"), ("SÁB", "Story enquete de novo")])]
y = 230
for wk, days in cal:
    d.text((960, y), wk, font=B(38), fill=PET); y += 50
    for dd, t in days:
        d.rounded_rectangle((960, y, 1060, y + 56), 12, fill=NAVY); d.text((1010, y + 28), dd, font=B(30), fill=GOLD, anchor="mm")
        d.text((1085, y + 8), t, font=R(36), fill=INK); y += 60
    y += 20
d.rounded_rectangle((960, y + 10, W - 80, y + 110), 20, fill=NAVY)
d.text((990, y + 60), "Responder direct e WhatsApp no mesmo dia.", font=B(36), fill=WHITE, anchor="lm")
pages.append(im)

pages[0].save(OUT, save_all=True, append_images=pages[1:], resolution=150)
for i, p in enumerate(pages): p.resize((877, 620)).save(f"/tmp/kp{i:02d}.png")
print("ok", len(pages))
