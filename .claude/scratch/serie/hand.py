import os, sys, math, random, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 24
OUT = os.path.expanduser("~/Downloads/editonny/2026-11-10-handdraw"); os.makedirs(OUT + "/a", exist_ok=True)
FONT = OUT + "/Caveat.ttf"
FINAL = "/mnt/c/Users/Felipe/Downloads/Atmosfera-Roteiro-Handdraw.mp4"
INK = (40, 38, 45); BLUE = (190, 95, 25); AMB = (30, 150, 235); GRN = (90, 150, 60); RED = (60, 60, 200); GREY = (150, 150, 155)  # BGR
PAPER = (222, 240, 248)
PX, PY, PW, PH = 70, 190, 940, 900; FLOOR = 760

# ---------- traco ----------
def resample(p, step=12):
    o = [p[0]]
    for a, b in zip(p, p[1:]):
        d = math.dist(a, b); n = max(1, int(d / step))
        o += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
    return o
class S:
    def __init__(s): s.l = []
    def add(s, p, c=INK, w=4): s.l.append((list(p), c, w)); return s
    def line(s, a, b, c=INK, w=4): return s.add([a, b], c, w)
    def rect(s, x, y, w_, h, c=INK, w=4): return s.add([(x, y), (x + w_, y), (x + w_, y + h), (x, y + h), (x, y)], c, w)
    def ell(s, x, y, rx, ry=None, c=INK, w=4, a0=0, a1=360):
        ry = ry or rx; n = 40
        return s.add([(x + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), y + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)], c, w)
    def hatch(s, x, y, w_, h, c=GREY, n=8):
        for k in range(n): s.line((x + w_ * k / n, y + h), (x + w_ * (k + 1) / n, y), c, 2)
        return s
    def dash(s, a, b, c=AMB, w=3, seg=22):
        d = math.dist(a, b); n = int(d / seg)
        for k in range(0, n, 2): s.line((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n), (a[0] + (b[0] - a[0]) * (k + 1) / n, a[1] + (b[1] - a[1]) * (k + 1) / n), c, w)
        return s
    def arrow(s, a, b, c=RED, w=5):
        s.line(a, b, c, w); t = math.atan2(b[1] - a[1], b[0] - a[0])
        for d in (2.6, -2.6): s.line(b, (b[0] + 30 * math.cos(t + d), b[1] + 30 * math.sin(t + d)), c, w)
        return s
def tree(s, x, y, k=1):
    s.line((x, y), (x, y - 150 * k), INK, 5)
    for dx, dy, r in [(0, -210, 70), (-55, -165, 50), (55, -165, 50)]: s.ell(x + dx * k, y + dy * k, r * k, c=GRN, w=4)

# ---------- personagens ----------
def person(s, x, role="c", face=1, walk=None, pose="down", y=FLOOR, h=1.0, talk=0.0):
    hr = 44 * h; hy = y - 370 * h; sh = y - 305 * h; hip = y - 165 * h
    col = BLUE if role == "c" else AMB
    s.ell(x, hy, hr, c=INK, w=5)
    if role == "c":  # cabelo + barba
        s.add([(x - hr, hy - 8), (x - hr * .7, hy - hr * 1.15), (x, hy - hr * 1.3), (x + hr * .7, hy - hr * 1.15), (x + hr, hy - 8)], INK, 8)
        s.add([(x - hr * .75, hy + 22 * h), (x, hy + hr * 1.0), (x + hr * .75, hy + 22 * h)], INK, 7)
    else:  # bone
        s.add([(x - hr, hy - 12), (x - hr * .6, hy - hr * 1.1), (x + hr * .6, hy - hr * 1.1), (x + hr, hy - 12), (x - hr, hy - 12)], AMB, 8)
        s.line((x + face * hr * .7, hy - 14), (x + face * hr * 1.7, hy - 8), AMB, 9)
    s.ell(x + face * 16 * h, hy - 6, 4, c=INK, w=5)
    m = 6 + 8 * talk
    s.ell(x + face * 16 * h, hy + 18 * h, 13 * h, m * h, c=INK, w=3) if talk > 0 else s.line((x + face * 6, hy + 20 * h), (x + face * 28 * h, hy + 18 * h), INK, 3)
    # tronco
    tw = 46 * h
    s.add([(x - tw, sh), (x + tw, sh), (x + tw * .85, hip), (x - tw * .85, hip), (x - tw, sh)], col, 6)
    s.hatch(x - tw * .8, sh + 10, tw * 1.6, hip - sh - 20, col, 6)
    if role == "c": s.ell(x + face * 18 * h, sh + 16, 5, c=RED, w=5)  # lapela
    # pernas
    if pose == "sit":
        kx = x + face * 120 * h
        for o in (-6, 6): s.add([(x + o, hip), (kx + o, hip + 6), (kx + o, y)], INK, 7)
    else:
        sw = math.sin(walk) * 45 * h if walk is not None else 16 * h
        s.add([(x - 14, hip), (x - 14 - sw * .5, (hip + y) / 2), (x - 14 - sw, y)], INK, 7)
        s.add([(x + 14, hip), (x + 14 + sw * .5, (hip + y) / 2), (x + 14 + sw, y)], INK, 7)
    # bracos
    ax = x + face * tw; bx = x - face * tw; hand = None
    if role == "v":
        hand = (ax + face * 95 * h, sh + 30 * h)
        s.add([(ax, sh + 8), (ax + face * 50 * h, sh + 60 * h), hand], INK, 7)
        s.add([(bx, sh + 8), (x + face * 55 * h, sh + 85 * h), hand], INK, 7)
        s.line(hand, (hand[0], hand[1] - 42 * h), INK, 7)  # gimbal
        s.rect(hand[0] - 15 * h, hand[1] - 100 * h, 30 * h, 58 * h, RED, 5)
        return (hand[0], hand[1] - 70 * h)
    sw = math.sin(walk) * 30 * h if walk is not None else 0
    s.add([(bx, sh + 8), (bx - face * (14 + sw) * h, sh + 80 * h), (bx - face * (10 + sw) * h, sh + 150 * h)], INK, 7)
    if pose == "point":
        hand = (ax + face * 150 * h, sh - 25 * h); s.add([(ax, sh + 8), (ax + face * 80 * h, sh), hand], INK, 7)
    elif pose == "key":
        hand = (ax + face * 95 * h, sh - 10 * h); s.add([(ax, sh + 8), (ax + face * 55 * h, sh + 60 * h), hand], INK, 7)
        s.ell(hand[0] + face * 8, hand[1] - 18, 13, c=AMB, w=5); s.line((hand[0] + face * 8, hand[1] - 5), (hand[0] + face * 8, hand[1] + 36), AMB, 5)
    elif pose == "table":
        s.add([(ax, sh + 8), (ax + face * 70 * h, sh + 90 * h), (ax + face * 130 * h, sh + 110 * h)], INK, 7)
    else:
        s.add([(ax, sh + 8), (ax + face * (14 + sw) * h, sh + 80 * h), (ax + face * (10 + sw) * h, sh + 150 * h)], INK, 7)
    return (x, hy)
def cone(s, cam, tgt):
    s.dash(cam, (tgt[0], tgt[1] - 55)); s.dash(cam, (tgt[0], tgt[1] + 190))
def inset(s, talk=0.0, bg=None, hand=None):
    # tela do celular: o que a camera ve
    x, y, w_, h = 650, 30, 260, 440
    s.rect(x, y, w_, h, RED, 6)
    cx, cy = x + w_ / 2, y + 205
    if bg == "tree": tree(s, x + 55, y + 200, .55)
    s.ell(cx, cy, 78, c=INK, w=5)
    s.add([(cx - 78, cy - 15), (cx - 50, cy - 90), (cx, cy - 102), (cx + 50, cy - 90), (cx + 78, cy - 15)], INK, 9)
    s.add([(cx - 58, cy + 35), (cx, cy + 80), (cx + 58, cy + 35)], INK, 8)
    s.ell(cx - 28, cy - 12, 6, c=INK, w=6); s.ell(cx + 28, cy - 12, 6, c=INK, w=6)
    s.ell(cx, cy + 35, 18, 4 + 14 * talk, c=INK, w=4)
    s.add([(x + 15, y + h - 5), (cx - 60, y + 325), (cx + 60, y + 325), (x + w_ - 15, y + h - 5)], BLUE, 7)
    if hand == "key":
        s.ell(x + 215, y + 330, 18, c=AMB, w=6); s.line((x + 215, y + 348), (x + 215, y + 410), AMB, 6)

# ---------- cenarios ----------
def walls(s): s.line((0, FLOOR), (PW, FLOOR), INK, 5); s.hatch(0, FLOOR + 8, PW, 40, GREY, 34)
def corredor(s):
    walls(s); s.rect(560, 250, 240, 510); s.add([(560, 250), (470, 300), (470, 760), (560, 760)], INK, 5); s.ell(490, 530, 9, c=AMB, w=5)
    s.ell(120, 90, 34, 12, c=AMB)
def sala(s):
    walls(s); s.ell(470, 120, 90, 34, c=AMB); s.line((470, 0), (470, 86))
    s.add([(620, 760), (620, 620), (900, 620), (900, 760)], BLUE, 5); s.add([(620, 620), (640, 540), (880, 540), (900, 620)], BLUE, 5)
    s.rect(50, 200, 170, 120); s.line((50, 260), (220, 260), GREY, 3)
def canteiro(s):
    walls(s); s.add([(620, 760), (620, 110)], AMB, 8); s.add([(460, 130), (900, 130)], AMB, 8); s.line((620, 110), (800, 130), AMB, 4); s.line((840, 130), (840, 330), INK, 3); s.rect(815, 330, 50, 34, INK, 4)
    for y in range(440, 760, 80): s.rect(420, y, 280, 80, GREY, 4)
    s.line((420, 440), (420, 380), GREY); s.line((700, 440), (700, 380), GREY)
def planta(s):
    walls(s); s.rect(350, 590, 500, 22); s.line((400, 612), (400, 760), INK, 7); s.line((800, 612), (800, 760), INK, 7)
    s.rect(420, 540, 230, 50, BLUE, 4); s.line((530, 540), (530, 590), BLUE, 3)
def mesa(s):
    walls(s); s.ell(530, 120, 90, 30, c=AMB); s.line((530, 0), (530, 90)); s.rect(400, 590, 400, 22); s.line((440, 612), (440, 760), INK, 7); s.line((760, 612), (760, 760), INK, 7)
    s.rect(560, 545, 74, 45, RED, 4); s.rect(660, 565, 100, 25, GREY, 3)
def varanda(s):
    walls(s); tree(s, 700, 640, 1.5); tree(s, 860, 640, 1.1)
    s.line((500, 500), (PW, 500), INK, 6)
    for x in range(520, PW, 42): s.line((x, 500), (x, 760), INK, 4)
    s.rect(380, 110, 110, 650, BLUE, 5); s.line((435, 110), (435, 760), BLUE, 3)
def bairro(s):
    s.line((30, 430), (910, 430), BLUE, 16)
    for x, n, m in [(90, "ATMOSFERA", ""), (340, "UNIP", "3 min"), (590, "USP", "5 min"), (840, "PARQUE", "9 min")]:
        s.ell(x, 430, 28, c=AMB if x == 90 else INK, w=8)
    s.ell(460, 110, 60, 28, c=INK); s.line((390, 90), (530, 90), INK, 3); s.ell(390, 90, 34, 7, c=RED, w=3); s.ell(530, 90, 34, 7, c=RED, w=3)
    s.dash((460, 140), (250, 390)); s.dash((460, 140), (670, 390))
    for x in (160, 280, 640, 770):
        s.rect(x, 590, 80, 170, GREY, 4)
    tree(s, 880, 760, .9); walls(s)
def quartos(s):
    walls(s); s.rect(30, 610, 270, 90); s.line((30, 700), (30, 760)); s.line((300, 700), (300, 760)); s.rect(35, 570, 70, 40, BLUE)
    s.rect(350, 610, 220, 16); s.line((370, 626), (370, 760)); s.line((550, 626), (550, 760)); s.rect(410, 530, 100, 72, GREY)
    s.rect(630, 420, 280, 60); s.rect(630, 640, 280, 60); s.line((640, 400), (640, 760), INK, 6); s.line((900, 400), (900, 760), INK, 6)
    for y in (500, 550, 600): s.line((850, y), (900, y), INK, 4)
def lazer(s):
    walls(s); s.add([(60, 760), (130, 640), (530, 640), (600, 760)], BLUE, 6)
    for x in (170, 300, 430): s.add([(x + k * 9, 700 + 8 * math.sin(k)) for k in range(10)], BLUE, 3)
    s.line((700, 610), (880, 610), INK, 8); s.rect(680, 560, 22, 100, RED, 5); s.rect(878, 560, 22, 100, RED, 5); tree(s, 620, 640, .7)
def fachada(s):
    walls(s); s.rect(260, 80, 420, 680)
    for r in range(6):
        for c in range(3): s.rect(300 + c * 125, 120 + r * 92, 90, 56, AMB if (r + c) % 2 else GREY, 4)
    tree(s, 130, 760, 1.2); tree(s, 810, 760, 1.2)
def stand(s):
    walls(s); s.rect(430, 280, 440, 480); s.rect(490, 330, 320, 110, AMB, 6); s.rect(560, 540, 180, 220, BLUE, 5)

# ---------- roteiro (cena, x corretor, pose, x video, inset, narrador, fala) ----------
SEC = [
("GANCHO", corredor, dict(cx=(700, 390), cf=-1, pose="key", vx=(300, 100), vf=1), None, "O corretor abre a porta com a chave. O videomaker vai na frente, andando de costas.", "Se você comete esses três erros, vai pagar aluguel pra sempre."),
("GANCHO", sala, dict(cx=(350, 350), cf=-1, vx=(130, 130), vf=1), {}, "Ele para no meio da sala. O videomaker chega perto e fecha no rosto.", "E o segundo pode te custar até o triplo de juros."),
("ERRO 1", canteiro, dict(cx=(260, 260), cf=-1, pose="point", vx=(60, 60), vf=1), None, "Corta pro canteiro de obras, ou pra maquete do lançamento.", "Erro número um: esperar juntar a entrada inteira do seu primeiro apartamento."),
("ERRO 1", planta, dict(cx=(280, 280), cf=1, pose="table", vx=(80, 80), vf=1), None, "Agora na mesa, com a planta aberta. O dedo dele corre pelo papel.", "Na planta, você tem a vantagem de parcelar a entrada durante a obra."),
("ERRO 1", sala, dict(cx=(350, 350), cf=-1, vx=(130, 130), vf=1), {}, "Volta pro rosto, bem perto.", "Ou seja, você não precisa esperar anos juntando dinheiro."),
("ERRO 2", mesa, dict(cx=(290, 290), cf=1, pose="sit", vx=(70, 70), vf=1), None, "Sentado à mesa de jantar, com a calculadora na frente. Tom de conversa.", "Erro número dois: aceitar o primeiro juro que o banco oferece."),
("ERRO 2", mesa, dict(cx=(290, 290), cf=1, pose="sit", vx=(70, 70), vf=1), {"chart": 1}, "Ele inclina pra frente. Deixa o topo da tela livre, que o gráfico entra ali.", "Olha só: no financiamento comum, a taxa chega perto de doze por cento ao ano. Já nos programas de habitação da Caixa, pra quem ganha até seis salários, o juro pode chegar a um terço disso."),
("ERRO 2", mesa, dict(cx=(290, 290), cf=1, pose="table", vx=(480, 480), vf=-1), None, "Detalhe da caneta circulando o número no papel.", "E isso muda tudo na parcela."),
("ERRO 3", varanda, dict(cx=(80, 330), cf=1, vx=(240, 560), vf=-1, walk=1), None, "Ele caminha até a varanda e abre a porta de vidro.", "E o erro número três: comprar longe de tudo."),
("ERRO 3", bairro, None, None, "Entra o drone mostrando o bairro. O mapa animado vem por cima.", "Aqui no Atmosfera é o contrário: a UNIP fica a três minutos, a USP a cinco e o Parque Villa-Lobos a nove."),
("O APÊ", varanda, dict(cx=(310, 310), cf=-1, vx=(90, 90), vf=1), {}, "Ele vira pra câmera, sorrindo.", "E o apê?"),
("O APÊ", varanda, dict(cx=None, vx=(90, 280), vf=1), None, "Agora só o videomaker. Tour sem ninguém em quadro, dois segundos em cada lugar.", "Tem varanda de frente pro verde,"),
("O APÊ", quartos, dict(cx=None, vx=(40, 560), vf=1, ), None, "Quarto de casal, escritório e o quarto com beliche.", "dois quartos, pra escritório ou pros filhos,"),
("O APÊ", lazer, dict(cx=None, vx=(40, 620), vf=1), None, "Piscina, depois academia.", "e um condomínio com piscina e academia."),
("O APÊ", fachada, dict(cx=None, vx=(800, 800), vf=-1), None, "Fachada ou stand, com a marca Cury aparecendo.", "Tudo isso feito pela Cury."),
("URGÊNCIA", stand, dict(cx=(320, 320), cf=-1, vx=(90, 90), vf=1), None, "Na entrada do stand de vendas.", "E as vendas abriram agora em novembro."),
("CTA", varanda, dict(cx=(310, 310), cf=-1, vx=(90, 90), vf=1), {"bg": "tree"}, "De volta à varanda, verde atrás, bem perto da lente. Olho no olho.", "Qual desses erros te dá mais medo?"),
("CTA", varanda, dict(cx=(310, 310), cf=-1, pose="key", vx=(90, 90), vf=1), {"bg": "tree", "hand": "key"}, "Ele mostra a chave na mão.", "Comenta ATMOSFERA, que eu faço a sua simulação, de graça."),
]
EXTRA = ["Chave girando na fechadura", "Luz da cozinha acendendo", "Torneira · tecido do sofá", "Vista da varanda", "Porta de vidro abrindo", "Beliche · pés entrando no apê"]
TECH = ["Microfone de lapela, sempre", "Celular na vertical, HDR desligado", "Cada fala: 1 take aberto + 1 fechado", "Uma frase por vez, olhando pra lente", "Gravar de dia, luzes do decorado acesas"]

def font(sz, wt=700):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
def wrap(t, f, mw):
    o, cur = [], ""
    for w in t.split():
        n = (cur + " " + w).strip()
        if f.getlength(n) > mw and cur: o.append(cur); cur = w
        else: cur = n
    return o + [cur]
def tts(txt, voice, name):
    p = f"{OUT}/a/{name}.mp3"
    if not os.path.exists(p):
        subprocess.run(["edge-tts", "--voice", voice, "--rate=+4%", "--text", txt, "--write-media", p], check=True, capture_output=True)
    return p, float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

def text_layer(lines_spec):
    """lines_spec: [(texto, font, cor RGB, x, y)] -> RGBA np"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for t, f, c, x, y in lines_spec: d.text((x, y), t, font=f, fill=c + (255,))
    return np.array(im)
def blend(fr, layer, y0, y1, xcut=None):
    a = layer[y0:y1, :, 3:4].astype(np.float32) / 255
    if xcut is not None:
        a = a.copy(); a[:, xcut:] = 0
    rgb = layer[y0:y1, :, 2::-1].astype(np.float32)
    fr[y0:y1] = (fr[y0:y1] * (1 - a) + rgb * a).astype(np.uint8)

rng = np.random.default_rng(3)
tex = (rng.normal(0, 2.2, (H, W, 1))).astype(np.float32)
paper = np.clip(np.array(PAPER, np.float32)[None, None] + tex, 0, 255).astype(np.uint8)
def draw(fr, strokes, seed, frac=1.0, ox=PX, oy=PY):
    rs = random.Random(seed)
    tot = sum(sum(math.dist(a, b) for a, b in zip(p, p[1:])) for p, _, _ in strokes) or 1; budget = tot * frac
    for p, c, w in strokes:
        ph, amp = rs.random() * 6, 2.0
        q = resample(p); L = sum(math.dist(a, b) for a, b in zip(p, p[1:]))
        if budget <= 0: break
        n = len(q) if budget >= L else max(2, int(len(q) * budget / max(L, 1))); budget -= L
        pts = [(ox + x + amp * math.sin(i * .5 + ph), oy + y + amp * math.cos(i * .37 + ph * 1.7)) for i, (x, y) in enumerate(q[:n])]
        cv2.polylines(fr, [np.array(pts, np.float32).reshape(-1, 1, 2).astype(np.int32) if False else np.round(np.array(pts) * 8).astype(np.int32).reshape(-1, 1, 2)], False, c, w, cv2.LINE_AA, 3)

fN, fS, fF, fH = font(52, 600), font(40, 700), font(66, 700), font(58, 700)
ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "fast", "-pix_fmt", "yuv420p", OUT + "/v.mp4"], stdin=subprocess.PIPE)
T = 0.0; audio = []
def emit(fr): ff.stdin.write(fr.tobytes())
RGB = lambda c: (c[2], c[1], c[0])
def card(title, sub, items, dur, narr=None, name=None):
    global T
    if narr:
        p, d = tts(narr, "pt-BR-FranciscaNeural", name); audio.append((p, T + .3)); dur = max(dur, d + 1)
    spec = [(title, font(110), RGB(BLUE), 80, 230)]; y = 370
    for l in wrap(sub, fH, 920): spec.append((l, fH, RGB(INK), 80, y)); y += 72
    y += 40; ys = []
    for it in items:
        ys.append(y)
        for l in wrap(it, font(64), 840): spec.append((l, font(64), RGB(INK), 170, y)); y += 76
        y += 26
    L = text_layer(spec); n = int(dur * FPS)
    for i in range(n):
        t = i / FPS; fr = paper.copy(); s = S()
        vis = min(len(ys), int(t / max(dur * .75 / max(len(ys), 1), .1)) + 1) if ys else 0
        yc = ys[vis] - 6 if vis < len(ys) else H
        blend(fr, L, 0, yc)
        for y0 in ys[:vis]:
            s.rect(90, y0 + 16, 46, 46, INK, 4); s.add([(98, y0 + 40), (112, y0 + 56), (146, y0 + 4)], GRN, 7)
        draw(fr, s.l, int(t * 8) % 3, ox=0, oy=0); emit(fr)
    T += n / FPS

card("Como gravar", "o vídeo dos 3 erros, cena por cena. Atmosfera Jaguaré.", [], 3.5, "Como gravar o vídeo dos três erros, cena por cena. São dois personagens: o corretor, que fala, e o videomaker, que filma.", "n0")
for i, (sec, bg, act, ins, narr, fala) in enumerate(SEC):
    pn, dn = tts(narr, "pt-BR-FranciscaNeural", f"n{i+1}"); pf, df = tts(fala, "pt-BR-AntonioNeural", f"f{i+1}")
    t1 = dn + .35; dur = t1 + df + .7; audio += [(pn, T + .1), (pf, T + .1 + t1)]
    nl = wrap(narr, fN, 930); fl = wrap("“" + fala + "”", fF, 900)
    if len(fl) > 5: fF2 = font(54); fl = wrap("“" + fala + "”", fF2, 920); lh = 60
    else: fF2 = fF; lh = 74
    Y1 = PY + PH + 20
    Ln = text_layer([(l, fN, RGB(BLUE), 75, Y1 + k * 58) for k, l in enumerate(nl)])
    Y2 = Y1 + len(nl) * 58 + 72
    Lf = text_layer([("corretor fala:", fS, RGB(GREY), 75, Y2 - 48)] + [(l, fF2, RGB(INK), 75, Y2 + k * lh) for k, l in enumerate(fl)])
    Lh = text_layer([(sec, font(84), RGB(RED), 75, 70), (f"cena {i+1} de {len(SEC)}", font(46, 500), RGB(GREY), 760, 95)])
    bgS = S(); bg(bgS)
    n = int(dur * FPS)
    for k in range(n):
        t = k / FPS; p = t / dur; seed = int(t * 8) % 3; fr = paper.copy()
        blend(fr, Lh, 0, 185)
        fs = S(); fs.rect(0, 0, PW, PH, INK, 5); draw(fr, fs.l, 7 + seed)
        draw(fr, bgS.l, 20 + seed, min(1, t / min(1.5, dur * .4)))
        talking = t > t1 and t < t1 + df; tk = (.5 + .5 * math.sin(t * 22)) if talking else 0
        if t > .7 and act:
            a = S(); mv = min(1, max(0, (t - .7) / max(dn, 1.5)))
            cp = None; vp = None
            moving = 0 < mv < 1
            vx = act["vx"][0] + (act["vx"][1] - act["vx"][0]) * mv
            vmove = moving and act["vx"][0] != act["vx"][1]
            vp = person(a, vx, "v", act["vf"], walk=(t * 9 if vmove else None))
            if act.get("cx"):
                cx = act["cx"][0] + (act["cx"][1] - act["cx"][0]) * mv
                cmove = moving and act["cx"][0] != act["cx"][1]
                pose = act.get("pose", "down")
                cp = person(a, cx, "c", act["cf"], walk=(t * 9 if cmove else None), pose=pose, talk=tk)
                cone(a, vp, cp)
                if talking:
                    a.ell(cp[0] + 40, cp[1] - 120, 62, 36, c=RED, w=4); a.line((cp[0] + 18, cp[1] - 86), (cp[0] + 8, cp[1] - 52), RED, 4)
                    for o in (-24, 0, 24): a.ell(cp[0] + 40 + o, cp[1] - 120, 4, c=RED, w=5)
            draw(fr, a.l, 40 + seed)
        if ins is not None and t > 1.0:
            a = S(); inset(a, tk, ins.get("bg"), ins.get("hand"))
            if ins.get("chart"):
                a.dash((665, 50), (895, 50), AMB, 3); a.dash((665, 125), (895, 125), AMB, 3); a.rect(680, 72, 190 * min(1, max(0, (t - t1) / 2)) + 1, 18, RED, 6); a.rect(680, 98, 62 * min(1, max(0, (t - t1 - 3) / 1)) + 1, 18, BLUE, 6)
            draw(fr, a.l, 60 + seed)
        xc = int(75 + 960 * min(1, t / max(dn, .1)))
        # revela linha a linha, narrador e fala
        pr = min(1, t / max(dn, .1)) * len(nl); done = int(pr)
        if done: blend(fr, Ln, Y1, min(H, Y1 + done * 58))
        if done < len(nl): blend(fr, Ln, Y1 + done * 58, Y1 + (done + 1) * 58, int(75 + 960 * (pr - done)))
        if t > t1 - .1:
            blend(fr, Lf, Y2 - 52, Y2 - 2)
            pr = min(1, (t - t1) / max(df, .1)) * len(fl); done = int(pr)
            if done: blend(fr, Lf, Y2, min(H, Y2 + done * lh))
            if done < len(fl): blend(fr, Lf, Y2 + done * lh, min(H, Y2 + (done + 1) * lh), int(75 + 960 * (pr - done)))
        emit(fr)
    T += n / FPS
card("Planos extras", "Sem fala, 3 a 4 segundos cada. Dez minutinhos no final.", EXTRA, 8, "No final, grava também esses planos sem fala, de três a quatro segundos cada. São eles que dão ritmo ao vídeo.", "nx")
card("Checklist", "Antes de apertar o rec:", TECH, 8, "E antes de apertar o rec, confere esse checklist. Boa gravação!", "ny")
ff.stdin.close(); ff.wait()
ins = []; fl = []
for i, (p, at) in enumerate(audio):
    ins += ["-i", p]; fl.append(f"[{i+1}:a]aresample=44100,adelay={int(at*1000)}:all=1[a{i}]")
fg = ";".join(fl) + ";" + "".join(f"[a{i}]" for i in range(len(audio))) + f"amix=inputs={len(audio)}:normalize=0,loudnorm=I=-14:TP=-1.5,apad[a]"
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUT + "/v.mp4"] + ins + ["-filter_complex", fg, "-map", "0:v", "-map", "[a]", "-t", str(T), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", FINAL], capture_output=True, text=True)
print("final", r.returncode, r.stderr[-500:], round(T, 1))
