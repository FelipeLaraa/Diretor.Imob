import cv2, numpy as np, subprocess, sys, json
SRC = "/mnt/c/Users/Felipe/Downloads/Atmosfera-3Erros-Story-Esfera-v2.mp4"
OUT = "/mnt/c/Users/Felipe/Downloads/Atmosfera-Teste-Transicoes.mp4"
WH = "/home/felipe/Downloads/editonny/2026-11-09-erros/project/assets/sfx/fast-whoosh.wav"
FPS = 30; W, H = 1080, 1920

# pass 1: frames reduzidos -> diff pra achar os cortes
cap = cv2.VideoCapture(SRC); small = []
while True:
    ok, f = cap.read()
    if not ok: break
    small.append(cv2.resize(f, (54, 96)).astype(np.int16))
N = len(small); diff = [0] + [int(np.abs(small[i] - small[i - 1]).mean()) for i in range(1, N)]
def cut(a, b):
    r = range(int(a * FPS), int(b * FPS)); return max(r, key=lambda i: diff[i])
C = {"erro1": cut(7.9, 8.6), "erro2": cut(18.6, 19.6), "erro3": cut(30.5, 31.6), "crash": cut(41.3, 42.4), "match": cut(53.0, 54.3)}
print("cuts", {k: (v, round(v / FPS, 2), diff[v]) for k, v in C.items()}, "N", N)

ease_in = lambda t: t ** 3
ease_out = lambda t: 1 - (1 - t) ** 3
ease_io = lambda t: 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def zoom(f, s, dx=0, dy=0):
    M = np.float32([[s, 0, W / 2 - s * W / 2 + dx], [0, s, H / 2 - s * H / 2 + dy]])
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def zblur(f, s0, s1, n=5):
    acc = np.zeros_like(f, np.float32)
    for k in range(n): acc += zoom(f, s0 + (s1 - s0) * k / (n - 1))
    return (acc / n).astype(np.uint8)
def lerp(a, b, p): return a + (b - a) * p
def rrect_mask(w, h, r):
    m = np.zeros((h, w), np.uint8); r = int(max(0, min(r, w // 2, h // 2)))
    cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
    for cx, cy in ((r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)): cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return m

cap = cv2.VideoCapture(SRC)
ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "20", "-preset", "fast", "-pix_fmt", "yuv420p", "/tmp/trans_v.mp4"], stdin=subprocess.PIPE)
frozen = None; sfx = []
PUNCH = [C["erro1"], C["erro2"], C["erro3"]]; CR = C["crash"]; MC = C["match"]; MD = 10
for i in range(N):
    ok, f = cap.read()
    if not ok: break
    o = f
    for c in PUNCH:  # punch-in: salto de escala + tremida no corte
        if c <= i < c + 6:
            t = (i - c) / 5; s = lerp(1.18, 1.0, ease_out(t)); sh = [(10, -6), (-8, 6), (4, -3)]
            dx, dy = sh[i - c] if i - c < 3 else (0, 0); o = zoom(f, s, dx, dy)
    if CR - 6 <= i < CR:  # crash: zoom acelerando ate o corte
        t = (i - (CR - 6) + 1) / 6; s1 = lerp(1.0, 3.0, ease_in(t)); s0 = lerp(1.0, 3.0, ease_in(max(0, t - 1 / 6)))
        o = zblur(f, s0, s1)
    if CR <= i < CR + 9:  # plano novo entra colado e recua
        t = (i - CR) / 8; s = lerp(2.6, 1.0, ease_out(t)); sp = lerp(2.6, 1.0, ease_out(max(0, t - 1 / 8)))
        o = zblur(f, sp, s) if i - CR < 4 else zoom(f, s)
    if i == MC - 1: frozen = f.copy()
    if MC <= i < MC + MD:  # match: Story cresce ate virar o rosto
        p = ease_io((i - MC + 1) / MD)
        w, h = int(lerp(210, W, p)), int(lerp(373, H, p)); cx, cy = lerp(145, W / 2, p), lerp(1114, H / 2, p)
        x0, y0, cw, ch = lerp(140, 0, p), lerp(340, 0, p), lerp(600, W, p), lerp(1066, H, p)
        crop = f[int(y0):int(y0 + ch), int(x0):int(x0 + cw)]; crop = cv2.resize(crop, (w, h), interpolation=cv2.INTER_AREA)
        m = rrect_mask(w, h, lerp(22, 0, p))
        ang = lerp(4.0, 0.0, p)
        M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, 1.0); M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
        layer = cv2.warpAffine(crop, M, (W, H)); mk = cv2.warpAffine(m, M, (W, H)).astype(np.float32)[..., None] / 255
        sm = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H)), (0, 0), 14).astype(np.float32)[..., None] / 255 * .5 * (1 - p)
        bg = frozen.astype(np.float32) * (1 - sm)
        # sombra deslocada
        bg = np.roll(bg, (16, 4), (0, 1))  if False else bg
        o = (bg * (1 - mk) + layer.astype(np.float32) * mk).astype(np.uint8)
    ff.stdin.write(o.tobytes())
ff.stdin.close(); ff.wait()
ats = [(CR - 5) / FPS, (MC - 2) / FPS] + [(c - 1) / FPS for c in PUNCH]
vols = [1.0, 0.7, 0.45, 0.45, 0.45]
ins = ["-i", "/tmp/trans_v.mp4", "-i", SRC]; fl = []
for k, (a, v) in enumerate(zip(ats, vols)):
    ins += ["-i", WH]; fl.append(f"[{k+2}:a]volume={v},adelay={int(a*1000)}:all=1[s{k}]")
fg = ";".join(fl) + ";[1:a]" + "".join(f"[s{k}]" for k in range(len(ats))) + f"amix=inputs={len(ats)+1}:normalize=0,alimiter=limit=0.95[a]"
r = subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", fg, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "28", "-preset", "medium", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT], capture_output=True, text=True)
print("final", r.returncode, r.stderr[-300:])
json.dump(C, open("/tmp/trans_cuts.json", "w"))
