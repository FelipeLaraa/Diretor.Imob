import numpy as np, subprocess, sys, os, json
A = json.load(open("anchors.json")); D = A["D"]
O = ""
pass
SR = 44100
N = int(D * SR)
SFXD = os.path.expanduser("~/Downloads/editonny/2026-11-16-matheus-corretor/assets/sfx/")
MUS = os.path.expanduser("~/.local/share/editonny/visuals/library/music/upbeat/upbeat-blue-skies.mp3")
EV = [tuple(e) for e in A["EV"]]
rng = np.random.default_rng(7)
CTA_T = A['cta']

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

peaks = {"flash": -12, "marker": -14, "fast-whoosh": -11, "pop": -10, "tick": -12, "dull-thud": -9, "notification-ding": -13}   # dB rel. voice peak
def synth(name):
    if name == "flash":
        n = int(0.22 * SR); tt = np.arange(n) / SR
        noise = rng.standard_normal(n); hp = noise - np.convolve(noise, np.ones(8) / 8, "same")
        zap = np.sin(2 * np.pi * (1400 + 5000 * tt / 0.22) * tt)
        return (0.7 * hp * np.exp(-tt / 0.05) + 0.5 * zap * np.exp(-tt / 0.07))
    if name == "marker":
        n = int(0.32 * SR); tt = np.arange(n) / SR
        noise = rng.standard_normal(n)
        bp = np.convolve(noise, np.ones(6) / 6, "same") - np.convolve(noise, np.ones(40) / 40, "same")
        wob = 0.6 + 0.4 * np.sin(2 * np.pi * 14 * tt)
        env = np.minimum(1, tt / 0.02) * np.minimum(1, (0.32 - tt) / 0.06)
        return bp * wob * env
s = np.zeros(N); cache = {}
for name, t0, g in EV:
    if name not in cache:
        x = synth(name) if name in ("flash", "marker") else load(SFXD + name + ".wav"); cache[name] = x / (np.max(np.abs(x)) + 1e-9)
    x = cache[name].copy()
    if name == "notification-ding": x = x * np.minimum(1, (len(x) - np.arange(len(x))) / (0.4 * SR))
    i0 = int(t0 * SR); n = min(len(x), N - i0)
    s[i0:i0 + n] += x[:n] * vpk * 10 ** ((peaks[name] + g) / 20)
mix = v + m + s
I = lufs(mix); gain = -14 - I
json.dump({"voice": -14, "music": -28, "mix_before": I, "gain": gain}, open("mixlog.json", "w"))
mix.astype(np.float32).tofile("mix_raw.f32")
subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "mix_raw.f32", "-af", f"volume={gain}dB,alimiter=limit=0.84:level=disabled:attack=3:release=60", "-ar", "48000", "mix_final.wav"])
print("mix I before", I, "gain", gain)
