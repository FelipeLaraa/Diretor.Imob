import os, sys, math, random, subprocess
HERE = sys.argv[1]
src = open(HERE + "/hand.py", encoding="utf-8").read().replace("\r", "")
exec(src[:src.index('card("Como gravar"')])
FINAL2 = "/mnt/c/Users/Felipe/Downloads/Atmosfera-Como-Gravar.mp4"
PREV = "/mnt/c/Users/Felipe/Downloads/Atmosfera-Previa-Final.mp4"
NARR = "pt-BR-FranciscaNeural"
LX, RX, PY0, PW2, PH2 = 40, 550, 330, 490, 871
K = 0.97

def drawk(img, strokes, seed, frac, ox, oy, k):
    rs = random.Random(seed)
    tot = sum(sum(math.dist(a, b) for a, b in zip(p, p[1:])) for p, _, _ in strokes) or 1; budget = tot * frac
    for p, c, w in strokes:
        ph = rs.random() * 6
        q = resample(p); L = sum(math.dist(a, b) for a, b in zip(p, p[1:]))
        if budget <= 0: break
        n = len(q) if budget >= L else max(2, int(len(q) * budget / max(L, 1))); budget -= L
        pts = [(ox + x * k + 1.8 * math.sin(i * .5 + ph), oy + y * k + 1.8 * math.cos(i * .37 + ph * 1.7)) for i, (x, y) in enumerate(q[:n])]
        cv2.polylines(img, [np.round(np.array(pts) * 8).astype(np.int32).reshape(-1, 1, 2)], False, c, max(2, int(round(w * k))), cv2.LINE_AA, 3)

def tripod(s, x, top=FLOOR - 300):
    for dx in (-55, 0, 55): s.line((x, top + 40), (x + dx, FLOOR), INK, 4)
    s.rect(x - 20, top - 30, 40, 70, RED, 6)
    return (x, top + 5)

def load(segs):
    out = []
    cap = cv2.VideoCapture(PREV)
    for sg in segs:
        src_, a, b = sg if len(sg) == 3 else (PREV,) + tuple(sg)
        cap = cv2.VideoCapture(src_)
        for _ in range(int(a * 30)): cap.grab()
        for _ in range(int((b - a) * 30)):
            ok, f = cap.read()
            if not ok: break
            f = cv2.resize(f, (PW2, 871), interpolation=cv2.INTER_AREA)
            out.append(f)
    return out

def scene_strokes(kind, t, talk):
    s = S()
    if kind == "sala":
        sala(s); tp = tripod(s, 230); cp = person(s, 520, "c", -1, talk=talk); cone(s, tp, cp)
    elif kind == "varanda":
        varanda(s); tp = tripod(s, 300); cp = person(s, 600, "c", -1, talk=talk); cone(s, tp, cp)
    elif kind == "fora":
        fachada(s); x = 760 - 200 * min(1, t / 4.0); tp = tripod(s, 300)
        cp = person(s, x, "c", -1, walk=t * 9 if t < 4 else None, pose="key"); cone(s, tp, cp)
    elif kind == "parado":
        walls(s); s.rect(40, 200, 170, 120); s.line((40, 260), (210, 260), GREY, 3)
        tp = tripod(s, 270, top=FLOOR - 390); cp = person(s, 560, "c", -1, talk=talk); cone(s, tp, cp)
        s.add([(700, 250), (760, 250)], RED, 5); s.add([(700, 270), (760, 270)], RED, 5)  # "parado"
    return s.l

def header_layer(et, title, sub, big, quote):
    spec = [(f"ETAPA {et} · {title}", font(84), RGB(RED), 40, 40), (sub, font(56, 600), RGB(GREY), 40, 150),
            ("VOCÊ GRAVA", font(64), RGB(BLUE), 130, 245), ("VIRA ISSO", font(64), RGB(AMB), 680, 245)]
    fb = font(100); y = 1240
    for l in wrap(big, fb, 1000): spec.append((l, fb, RGB(INK), (W - fb.getlength(l)) / 2, y)); y += 104
    y += 14; fq = font(60, 600)
    for l in wrap(quote, fq, 960)[:3]: spec.append((l, fq, RGB((95, 95, 100)), 60, y)); y += 68
    return text_layer(spec)

def dots(s, et):
    for k in (1, 2, 3):
        x = 540 + (k - 2) * 150
        s.ell(x, 1790, 46, c=AMB if k == et else GREY, w=7 if k == et else 4)
    return s

def cena(et, title, sub, kind, big, quote, narr, name, clips):
    global T
    pn, dn = tts(narr, NARR, name); audio.append((pn, T + .2))
    dur = max(dn + 1.0, 5.0)
    L = header_layer(et, title, sub, big, quote)
    fl = []
    for i, n in ((1, ""), (2, ""), (3, "")):
        fl.append((i, str(i)))
    nums = text_layer([(str(k), font(64), RGB(AMB if k == et else GREY), 540 + (k - 2) * 150 - 14, 1752) for k in (1, 2, 3)])
    frames = load(clips); n = int(dur * FPS)
    for i in range(n):
        t = i / FPS; seed = int(t * 8) % 3; fr = paper.copy()
        blend(fr, L, 0, 330); blend(fr, L, 1210, 1700); blend(fr, nums, 1740, 1840)
        talk = (.5 + .5 * math.sin(t * 22)) if (kind != "fora" and t > .6) else 0
        pan = paper[PY0:PY0 + PH2, LX:LX + PW2].copy()
        cx = {"sala": 380, "varanda": 450, "fora": 520, "parado": 415}[kind]
        drawk(pan, scene_strokes(kind, t, talk), 20 + seed, min(1, t / .9), PW2 / 2 - cx * K, 0, K)
        fr[PY0:PY0 + PH2, LX:LX + PW2] = pan
        if t > .8 and frames:
            fr[PY0:PY0 + PH2, RX:RX + PW2] = frames[min(len(frames) - 1, int((t - .8) * 30)) % len(frames)]
        b = S(); b.rect(LX, PY0, PW2, PH2, INK, 5); b.rect(RX, PY0, PW2, PH2, AMB if t > .8 else GREY, 6)
        b.arrow((470, 285), (600, 285), RED, 6); dots(b, et)
        drawk(fr, b.l, 7 + seed, 1, 0, 0, 1)
        emit(fr)
    T += n / FPS

def bigcard(num, title, sub, dur, narr, name):
    global T
    pn, dn = tts(narr, NARR, name); audio.append((pn, T + .2)); dur = max(dur, dn + .8)
    spec = []
    if num: spec.append((str(num), font(300), RGB(RED), 540 - font(300).getlength(str(num)) / 2, 470))
    ft = font(130); spec.append((title, ft, RGB(INK), (W - ft.getlength(title)) / 2, 960))
    fs_ = font(76, 600)
    yy = 1120
    for l in wrap(sub, fs_, 960): spec.append((l, fs_, RGB(BLUE), (W - fs_.getlength(l)) / 2, yy)); yy += 86
    L = text_layer(spec); n = int(dur * FPS)
    for i in range(n):
        t = i / FPS; fr = paper.copy(); blend(fr, L, 0, H)
        b = S()
        if num: b.ell(540, 690, 220, c=AMB, w=10)
        else:
            for k in (1, 2, 3): b.ell(540 + (k - 2) * 200, 690, 80, c=AMB, w=8)
        drawk(fr, b.l, 3 + int(t * 8) % 3, min(1, t / .8), 0, 0, 1)
        if not num:
            nl = text_layer([(str(k), font(110), RGB(RED), 540 + (k - 2) * 200 - 26, 620) for k in (1, 2, 3)]) if i == 0 else nl
            blend(fr, nl, 600, 800)
        emit(fr)
    T += n / FPS

bigcard(None, "COMO GRAVAR", "3 etapas · uns 15 minutos", 4, "Como gravar o seu vídeo. São três etapas, e leva uns quinze minutos.", "g0")
bigcard(1, "DENTRO DO APÊ", "celular no tripé", 3, "Etapa um: dentro do apartamento, com o celular no tripé.", "g1")
cena(1, "DENTRO DO APÊ", "celular no tripé", "sala", "NA SALA: O COMEÇO", "“Se você comete esses três erros, vai pagar aluguel pra sempre…”", "Na sala, você fala o começo do vídeo.", "g2", [(0.4, 4.4), (4.6, 7.0)])
cena(1, "DENTRO DO APÊ", "celular no tripé", "varanda", "NA VARANDA: O FINAL", "“Qual desses erros te dá mais medo? Comenta ATMOSFERA…”", "Na varanda, você fala o final, chamando pra comentar.", "g3", [(59.2, 63.6)])
bigcard(2, "LÁ FORA", "sem falar nada", 3, "Etapa dois: lá fora, sem falar nada.", "h4")
cena(2, "LÁ FORA", "sem falar nada", "fora", "GRAVE À VONTADE: 1 A 2 MINUTOS", "Chegando no prédio, a fachada, a portaria, a chave na porta. A gente escolhe o melhor pedaço.", "Aqui você grava à vontade, uns dois minutos: chegando no prédio, a fachada, a portaria e a chave na porta. A gente escolhe o melhor pedaço.", "h5", [(OUT + "/ex_fora.mp4", 0.0, 5.8)])
bigcard(3, "PARADO", "olhando pro celular", 3, "Etapa três: parado, olhando pro celular.", "g6")
cena(3, "PARADO", "vira a moldura do vídeo", "parado", "PARADO: AS OUTRAS 5 FRASES", "Frases 2, 3, 4, 5 e 6 da folha. Sem se mexer.", "Aqui você lê as outras cinco frases da folha, sem se mexer. O seu rosto vira essa moldura.", "g7", [(13.0, 16.0), (26.2, 29.2), (38.2, 41.2), (57.0, 58.6)])
card("Antes de gravar", "", ["Celular em pé", "Microfone na camisa", "Gravar de dia", "Errou? Repete a frase, sem parar"], 8, "Antes de gravar: celular em pé, microfone na camisa, e grave de dia. Errou? Repete a frase, sem parar a gravação.", "g8")
bigcard(None, "PRONTO!", "o resto é com a gente", 3, "Pronto! O resto é com a gente.", "g9")
ff.stdin.close(); ff.wait()
ins = []; fl = []
for i, (p, at) in enumerate(audio):
    ins += ["-i", p]; fl.append(f"[{i+1}:a]aresample=44100,adelay={int(at*1000)}:all=1[a{i}]")
fg = ";".join(fl) + ";" + "".join(f"[a{i}]" for i in range(len(audio))) + f"amix=inputs={len(audio)}:normalize=0,loudnorm=I=-14:TP=-1.5,apad[a]"
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUT + "/v.mp4"] + ins + ["-filter_complex", fg, "-map", "0:v", "-map", "[a]", "-t", str(T), "-c:v", "libx264", "-crf", "26", "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", FINAL2], capture_output=True, text=True)
print("final", r.returncode, r.stderr[-400:], round(T, 1))
