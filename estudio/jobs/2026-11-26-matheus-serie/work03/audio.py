import numpy as np, subprocess, sys, os, json
os.chdir(os.path.expanduser("~/Downloads/editonny/2026-11-26-matheus-serie/work03"))
SR = 44100
D = 25.4
N = int(D * SR)
SFXD = os.path.expanduser("~/Downloads/editonny/2026-11-16-matheus-corretor/assets/sfx/")

def load(path, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path] + (["-af", af] if af else []) + ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.check_output(cmd), dtype=np.float32).astype(np.float64)

def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)

# ---- voice chain
voice = load("voice.wav", "highpass=f=90,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=-20dB:ratio=3.5:attack=8:release=120:makeup=3")
v = np.zeros(N); v[:min(N, len(voice))] = voice[:N]
vpk = np.max(np.abs(v)); v = v / vpk * 0.7   # voice peak -3 dBFS
vact = np.abs(v) > 0.01

# ---- music synth (96 bpm, Am F C G)
rng = np.random.RandomState(7)
bpm = 96.0; beat = 60 / bpm
m = np.zeros(N)
def tone(freq, t0, dur, amp, dec=0.35, harm=(1, .35, .12)):
    i0 = int(t0 * SR); n = int(dur * SR)
    if i0 >= N: return
    n = min(n, N - i0); tt = np.arange(n) / SR
    y = sum(h * np.sin(2 * np.pi * freq * (k + 1) * tt) for k, h in enumerate(harm))
    env = np.minimum(1, tt / 0.006) * np.exp(-tt / dec)
    m[i0:i0 + n] += y * env * amp
def f(n): return 440 * 2 ** ((n - 69) / 12)
chords = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
bars = int(D / (4 * beat)) + 2
for b in range(bars):
    root, ch = chords[b % 4]
    t0 = b * 4 * beat
    tone(f(root), t0, 4 * beat, 0.55, dec=1.2, harm=(1, .25))
    for k in range(8):
        note = ch[[0, 1, 2, 1, 2, 1, 0, 1][k]] + 12
        tone(f(note), t0 + k * beat / 2, 0.5, 0.22 if k % 2 == 0 else 0.15, dec=0.28)
    # soft kick on 1 and 3, hat on offbeats
    for kb in (0, 2):
        tk = t0 + kb * beat; i0 = int(tk * SR); n = int(0.18 * SR)
        if i0 + n < N:
            tt = np.arange(n) / SR; fr = 45 + 70 * np.exp(-tt * 30)
            m[i0:i0 + n] += 0.5 * np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 16)
    for kb in range(8):
        if kb % 2 == 1:
            tk = t0 + kb * beat / 2; i0 = int(tk * SR); n = int(0.05 * SR)
            if i0 + n < N:
                nz = rng.randn(n); nz = np.diff(np.concatenate([[0], nz]))
                m[i0:i0 + n] += 0.08 * nz * np.exp(-np.arange(n) / SR * 70)
# pad
tt = np.arange(N) / SR
pad = np.zeros(N)
for b in range(bars):
    root, ch = chords[b % 4]
    a = int(b * 4 * beat * SR); z = min(N, int((b + 1) * 4 * beat * SR) + int(0.3 * SR))
    if a >= N: break
    seg = np.arange(z - a) / SR
    env = np.minimum(1, seg / 0.5) * np.minimum(1, (z - a - np.arange(z - a)) / (0.3 * SR))
    for nn in ch:
        pad[a:z] += np.sin(2 * np.pi * f(nn) * seg) * env * 0.05
m += pad
m *= np.minimum(1, tt / 0.8) * np.minimum(1, (D - tt) / 1.8)
# music level: 18 dB under the voice (RMS over speech)
vr = rms_db(v[vact]); mr = rms_db(m)
m *= 10 ** ((vr - 18 - mr) / 20)
# ducking by voice envelope (-7 dB, attack 15 ms, release 400 ms)
env = np.abs(v); k = np.ones(int(0.02 * SR)) / int(0.02 * SR); env = np.convolve(env, k, "same")
gate = (env > 0.02).astype(float)
duck = np.zeros(N); cur = 0.0
a_att = 1 - np.exp(-1 / (0.015 * SR)); a_rel = 1 - np.exp(-1 / (0.4 * SR))
for i in range(0, N):
    tgt = gate[i]; cur += (tgt - cur) * (a_att if tgt > cur else a_rel); duck[i] = cur
m *= 10 ** (-7 * duck / 20)

# ---- SFX
sfx_ev = [
 ("fast-whoosh", 0.05), ("tick", 0.55), ("pop", 2.0), ("dull-thud", 4.46), ("fast-whoosh", 6.45),
 ("pop", 8.6), ("tick", 9.55), ("pop", 10.65), ("tick", 12.15), ("pop", 13.06), ("tick", 14.65),
 ("fast-whoosh", 15.1), ("dull-thud", 15.7), ("fast-whoosh", 16.6), ("pop", 17.65), ("notification-ding", 21.4), ("fast-whoosh", 21.95)]
s = np.zeros(N)
peaks = {"fast-whoosh": -13, "pop": -12, "tick": -14, "dull-thud": -11, "notification-ding": -15}
cache = {}
for name, t0 in sfx_ev:
    if name not in cache:
        x = load(SFXD + name + ".wav"); cache[name] = x / (np.max(np.abs(x)) + 1e-9)
    x = cache[name]
    # voice peak is -3 dBFS -> sfx peaks at (-3 + rel)
    g = 10 ** ((-3 + peaks[name] - 0) / 20) if False else 10 ** ((peaks[name]) / 20)
    i0 = int(t0 * SR); n = min(len(x), N - i0)
    if name == "notification-ding": x = x * np.minimum(1, (len(x) - np.arange(len(x))) / (0.4 * SR))
    s[i0:i0 + n] += x[:n] * g

mix = v + m + s
json.dump({"voice_rms": vr, "music_rms": rms_db(m), "sfx_peak": float(np.max(np.abs(s)))}, open("mixlog.json", "w"))
raw = "mix_raw.f32"; mix.astype(np.float32).tofile(raw)
# loudness: measure, linear gain to -14 LUFS, limiter
r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", raw, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
I = float([l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
gain = -14 - I
print("I raw", I, "gain", gain)
subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", raw, "-af", f"volume={gain}dB,alimiter=limit=0.84:level=disabled:attack=3:release=60", "-ar", "48000", "mix_final.wav"])
