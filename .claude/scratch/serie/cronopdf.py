import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
FD, K, E, OUT = sys.argv[1:5]
W, H = 1754, 1240
BG, CARD, ACC, CREAM, MUTE, BLUE = (33, 21, 17), (52, 34, 28), (240, 78, 48), (244, 236, 224), (176, 156, 144), (70, 130, 190)
def O(s):
    f = ImageFont.truetype(FD + "/Oswald.ttf", s)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
B = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-ExtraBold.ttf", s)
R = lambda s: ImageFont.truetype(FD + "/BarlowCondensed-Bold.ttf", s)
def wrap(d, t, f, mw):
    o, c = [], ""
    for w in t.split():
        n = (c + " " + w).strip()
        if d.textlength(n, font=f) > mw and c: o.append(c); c = w
        else: c = n
    return o + [c]
def pic(src):
    p = (K if src.startswith("reel") else E) + "/" + src + ".png"
    return Image.open(p).convert("RGB")
# (dia, onde, [arquivos], nome, o que fazer)
DAYS = [
 (1, "FEED · REEL", ["reel1"], "Cansado de pagar aluguel?", "Reel 1"),
 (2, "STORY", ["01-entrada"], "Sai do aluguel com R$ 500", "Cola a enquete “Você paga aluguel?”"),
 (3, "FEED · CARROSSEL", ["posts/postA-1"], "Barra Funda, entrada de R$ 500", "3 fotos, na ordem"),
 (4, "STORY", ["02-parcela"], "Parcela que cabe no bolso", "Só postar"),
 (5, "FEED · REEL", ["reel2"], "Ganho 4.700, consigo?", "Reel 2"),
 (6, "STORY", ["04-ate-3-pessoas"], "Junta até 3 pessoas na renda", "Cola a caixinha “Sua renda dá?”"),
 (7, "FEED · REEL", ["reel4"], "Barra Funda pagando barato", "Reel 4"),
 (8, "2 STORIES", ["03-caixa", "06-mapa-barra-funda"], "100% financiado + perto de tudo", "Um depois do outro"),
 (9, "FEED · REEL", ["reel3"], "Do lado do Villa-Lobos", "Reel 3"),
 (10, "STORY", ["06b-mapa-villa-lobos"], "Villa-Lobos, entrada de R$ 800", "Só postar"),
 (11, "FEED · CARROSSEL", ["posts/postB-1"], "Villa-Lobos, entrada de R$ 800", "3 fotos, na ordem"),
 (12, "STORY", ["05-lazer"], "Condomínio completo", "Depois, reposta o Reel do dia 1"),
]
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
d.text((70, 40), "12 DIAS DE POSTAGEM", font=O(84), fill=CREAM)
d.text((70, 150), "Um por dia. Feed num dia, story no outro. Tudo já está pronto na sua pasta.", font=R(38), fill=MUTE)
cw, ch, gx, gy, x0, y0 = 254, 470, 18, 22, 70, 222
for i, (n, where, files, name, todo) in enumerate(DAYS):
    x = x0 + (i % 6) * (cw + gx); y = y0 + (i // 6) * (ch + gy); feed = where.startswith("FEED")
    d.rounded_rectangle((x, y, x + cw, y + ch), 20, fill=CARD)
    d.text((x + 16, y + 8), str(n), font=O(54), fill=ACC if feed else CREAM)
    tw = d.textlength(where, font=B(22)) + 24
    d.rounded_rectangle((x + cw - tw - 12, y + 22, x + cw - 12, y + 56), 17, fill=ACC if feed else (92, 66, 56)); d.text((x + cw - 12 - tw / 2, y + 39), where, font=B(22), fill=CREAM, anchor="mm")
    tw_, th = cw - 32, 250
    if len(files) == 1:
        t = ImageOps.fit(pic(files[0]), (tw_, th), Image.LANCZOS, centering=(.5, .28)); boxes = [(t, x + 16)]
    else:
        w2 = (tw_ - 8) // 2; boxes = [(ImageOps.fit(pic(f), (w2, th), Image.LANCZOS, centering=(.5, .28)), x + 16 + j * (w2 + 8)) for j, f in enumerate(files)]
    for t, tx in boxes:
        m = Image.new("L", t.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, t.width - 1, t.height - 1), 14, fill=255); im.paste(t, (tx, y + 76), m)
    yy = y + 76 + th + 12
    for l in wrap(d, name.upper(), B(27), cw - 32)[:2]: d.text((x + 16, yy), l, font=B(27), fill=CREAM); yy += 30
    yy = y + ch - 62
    for l in wrap(d, todo, R(23), cw - 32)[:2]: d.text((x + 16, yy), l, font=R(23), fill=MUTE); yy += 25
im.save(OUT); im.resize((1228, 868)).save("/tmp/crono.png"); print("ok")
