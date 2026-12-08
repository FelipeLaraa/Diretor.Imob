import numpy as np, subprocess, sys, os, json
P = sys.argv[1]; D = float(sys.argv[2])
O = os.path.expanduser("~/Downloads/editonny/2026-11-26-matheus-serie/")
os.chdir(O + "work" + P)
SR = 44100
N = int(D * SR)
SFXD = os.path.expanduser("~/Downloads/editonny/2026-11-16-matheus-corretor/assets/sfx/")
MUS = os.path.expanduser("~/.local/share/editonny/visuals/library/music/upbeat/upbeat-blue-skies.mp3")
EV = {
 "03": [("fast-whoosh", 0.05), ("tick", 0.55), ("pop", 2.0), ("dull-thud", 4.46), ("fast-whoosh", 6.45),
        ("pop", 8.6), ("tick", 9.55), ("pop", 10.65), ("tick", 12.15), ("pop", 13.06), ("tick", 14.65),
        ("fast-whoosh", 15.1), ("dull-thud", 15.7), ("fast-whoosh", 16.6), ("pop", 17.65), ("notification-ding", 21.4), ("fast-whoosh", 21.85)],
 "04": [("fast-whoosh", 0.1), ("pop", 2.4), ("tick", 2.85), ("pop", 4.05), ("pop", 4.2), ("tick", 5.65), ("fast-whoosh", 7.3),
        ("tick", 7.55), ("fast-whoosh", 8.65), ("tick", 9.2), ("dull-thud", 9.4), ("fast-whoosh", 12.15), ("pop", 13.3), ("notification-ding", 17.0), ("fast-whoosh", 17.45)],
 "05": [("fast-whoosh", 0.15), ("tick", 2.9), ("tick", 3.55), ("tick", 6.2), ("pop", 6.3), ("tick", 7.1), ("pop", 7.2), ("dull-thud", 8.95),
        ("pop", 10.5), ("fast-whoosh", 11.2), ("tick", 13.6), ("tick", 15.2), ("pop", 15.6), ("fast-whoosh", 16.5), ("tick", 18.4), ("pop", 18.5), ("tick", 18.65),
        ("fast-whoosh", 18.95), ("dull-thud", 19.1), ("dull-thud", 19.2), ("notification-ding", 19.6), ("pop", 20.0), ("tick", 20.75), ("notification-ding", 20.9),
        ("fast-whoosh", 22.8), ("pop", 24.0), ("pop", 24.3), ("pop", 24.75), ("pop", 25.2), ("pop", 25.55), ("pop", 25.8)],
 "07": [("fast-whoosh", 0.15), ("pop", 0.35), ("fast-whoosh", 3.1), ("tick", 3.7), ("tick", 4.4), ("tick", 5.0), ("dull-thud", 5.1), ("tick", 5.6),
        ("fast-whoosh", 6.6), ("pop", 7.5), ("tick", 7.9), ("fast-whoosh", 8.95), ("tick", 9.6), ("pop", 10.0), ("pop", 11.6), ("notification-ding", 12.7), ("fast-whoosh", 13.1)],
 "13": [("fast-whoosh", 0.15), ("fast-whoosh", 1.9), ("tick", 4.4), ("pop", 5.1), ("fast-whoosh", 6.4), ("tick", 7.7), ("pop", 8.3), ("pop", 9.4),
        ("fast-whoosh", 10.15), ("tick", 11.5), ("pop", 11.9), ("pop", 12.7), ("fast-whoosh", 13.25), ("tick", 14.4), ("pop", 14.9), ("fast-whoosh", 16.8), ("pop", 17.1),
        ("tick", 18.7), ("fast-whoosh", 19.9), ("pop", 20.55), ("pop", 20.8), ("pop", 21.2), ("pop", 21.6), ("pop", 21.95), ("pop", 22.15), ("pop", 22.3)],
 "08": [("fast-whoosh", 0.4), ("pop", 0.6), ("dull-thud", 3.2), ("pop", 4.15), ("fast-whoosh", 5.8), ("tick", 6.05), ("fast-whoosh", 8.7), ("pop", 8.95),
        ("tick", 10.35), ("fast-whoosh", 10.55), ("dull-thud", 10.9), ("dull-thud", 10.97), ("notification-ding", 11.2), ("pop", 11.85), ("fast-whoosh", 12.4), ("dull-thud", 13.05), ("pop", 14.1), ("fast-whoosh", 15.5)],
 "10": [("fast-whoosh", 0.1), ("tick", 0.4), ("tick", 1.0), ("pop", 1.95), ("fast-whoosh", 2.1), ("tick", 2.4), ("tick", 3.0), ("pop", 3.4), ("fast-whoosh", 3.55), ("tick", 4.1), ("pop", 5.0),
        ("tick", 5.9), ("pop", 6.7), ("fast-whoosh", 7.05), ("tick", 7.4), ("pop", 8.6), ("tick", 8.95), ("fast-whoosh", 9.2), ("tick", 9.5), ("tick", 10.0), ("pop", 10.7), ("notification-ding", 11.4), ("fast-whoosh", 11.8), ("dull-thud", 12.0)],
 "02": [("fast-whoosh", 0.08), ("tick", 0.5), ("tick", 0.64), ("tick", 0.78), ("tick", 0.92), ("pop", 1.35),
        ("pop", 2.95), ("tick", 4.5), ("pop", 5.7), ("dull-thud", 6.6), ("fast-whoosh", 7.62), ("dull-thud", 9.25),
        ("tick", 10.5), ("notification-ding", 12.7), ("fast-whoosh", 13.95), ("pop", 14.62), ("pop", 16.55),
        ("fast-whoosh", 17.35), ("fast-whoosh", 18.55)],
}[P]
CTA_T = float(sys.argv[3])  # start of the CTA line

def load(path, af=None, ss=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss else []) + ["-i", path] + (["-af", af] if af else []) + ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.check_output(cmd), dtype=np.float32).astype(np.float64)

def lufs(x):
    open("/tmp/mt_l.f32", "wb").write(x.astype(np.float32).tobytes())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "/tmp/mt_l.f32", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    return float([l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])

voice = load("voice.wav", "highpass=f=90,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=-20dB:ratio=3.5:attack=8:release=120:makeup=3")
v = np.zeros(N); v[:min(N, len(voice))] = voice[:N]
v *= 10 ** ((-14 - lufs(v)) / 20)            # voice alone = -14 LUFS
vpk = np.max(np.abs(v))

m = load(MUS, "afade=t=in:st=0:d=0.3")
m = m[:N] if len(m) >= N else np.pad(m, (0, N - len(m)))
tt = np.arange(N) / SR
m *= np.minimum(1, (D - tt) / 0.4)           # fade-out 0.4
m *= 10 ** ((-28 - lufs(m)) / 20)            # music alone = -28 LUFS
m *= np.where(tt >= CTA_T, 10 ** (-4 / 20), 1.0)   # -4 dB on CTA
env = np.convolve(np.abs(v), np.ones(int(0.02 * SR)) / int(0.02 * SR), "same")
gate = (env > 0.02 * vpk / 0.7).astype(float)
duck = np.zeros(N); cur = 0.0
a_att = 1 - np.exp(-1 / (0.015 * SR)); a_rel = 1 - np.exp(-1 / (0.4 * SR))
for i in range(N):
    tg = gate[i]; cur += (tg - cur) * (a_att if tg > cur else a_rel); duck[i] = cur
m *= 10 ** (-7 * duck / 20)

peaks = {"fast-whoosh": -11, "pop": -10, "tick": -12, "dull-thud": -9, "notification-ding": -13}   # dB rel. voice peak
s = np.zeros(N); cache = {}
for name, t0 in EV:
    if name not in cache:
        x = load(SFXD + name + ".wav"); cache[name] = x / (np.max(np.abs(x)) + 1e-9)
    x = cache[name].copy()
    if name == "notification-ding": x = x * np.minimum(1, (len(x) - np.arange(len(x))) / (0.4 * SR))
    i0 = int(t0 * SR); n = min(len(x), N - i0)
    s[i0:i0 + n] += x[:n] * vpk * 10 ** (peaks[name] / 20)
mix = v + m + s
I = lufs(mix); gain = -14 - I
json.dump({"voice": -14, "music": -28, "mix_before": I, "gain": gain}, open("mixlog.json", "w"))
mix.astype(np.float32).tofile("mix_raw.f32")
subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "mix_raw.f32", "-af", f"volume={gain}dB,alimiter=limit=0.84:level=disabled:attack=3:release=60", "-ar", "48000", "mix_final.wav"])
print("mix I before", I, "gain", gain)
