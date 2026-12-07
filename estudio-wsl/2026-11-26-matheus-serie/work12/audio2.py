import numpy as np, subprocess, sys, os, json
P = sys.argv[1]; D = float(sys.argv[2])
O = os.path.expanduser("~/Downloads/editonny/2026-11-26-matheus-serie/")
os.chdir(O + "work" + P)
SR = 44100
N = int(D * SR)
SFXD = os.path.expanduser("~/Downloads/editonny/2026-11-16-matheus-corretor/assets/sfx/")
MUS = os.path.expanduser("~/.local/share/editonny/visuals/library/music/upbeat/upbeat-blue-skies.mp3")
EV = {
 "03": [("fast-whoosh",0.25),("pop",0.3),("pop",1.3),("pop",1.7),("pop",2.1),("dull-thud",4.4),("tick",7.1),("tick",7.8),("tick",8.5),("fast-whoosh",10.4),("tick",10.55),("tick",10.8),("tick",11.05),("pop",12.3),("tick",13.65),("pop",15.7),("fast-whoosh",16.0),("pop",16.3),("pop",16.5),("pop",16.95),("pop",17.4),("pop",17.75),("pop",18.05),("pop",18.3)],
 "04": [('fast-whoosh', 0.25), ('pop', 0.3), ('pop', 2.9), ('tick', 0.75), ('tick', 1.09), ('tick', 1.43), ('tick', 1.77), ('dull-thud', 2.11), ('tick', 2.45), ('tick', 2.79), ('tick', 3.13), ('tick', 3.47), ('dull-thud', 3.81), ('tick', 4.15), ('tick', 4.49), ('tick', 4.83), ('tick', 5.17), ('dull-thud', 5.51), ('tick', 5.85), ('tick', 6.19), ('tick', 6.53), ('tick', 6.87), ('dull-thud', 7.21), ('tick', 3.6), ('tick', 5.2), ('pop', 7.9), ('fast-whoosh', 9.05), ('pop', 10.5), ('fast-whoosh', 11.6), ('pop', 12.0), ('tick', 12.3), ('fast-whoosh', 13.5), ('pop', 13.65), ('pop', 13.8), ('pop', 14.25), ('pop', 14.7), ('pop', 15.05), ('pop', 15.35), ('pop', 15.6)],
 "05": [("fast-whoosh", 0.15), ("tick", 2.9), ("tick", 3.55), ("tick", 6.2), ("pop", 6.3), ("tick", 7.1), ("pop", 7.2), ("dull-thud", 8.95),
        ("pop", 10.5), ("fast-whoosh", 11.2), ("tick", 13.6), ("tick", 15.2), ("pop", 15.6), ("fast-whoosh", 16.5), ("tick", 18.4), ("pop", 18.5), ("tick", 18.65),
        ("fast-whoosh", 18.95), ("dull-thud", 19.1), ("dull-thud", 19.2), ("notification-ding", 19.6), ("pop", 20.0), ("tick", 20.75), ("notification-ding", 20.9),
        ("fast-whoosh", 22.8), ("pop", 24.0), ("pop", 24.3), ("pop", 24.75), ("pop", 25.2), ("pop", 25.55), ("pop", 25.8)],
 "07": [("fast-whoosh",0.15),("pop",0.3),("fast-whoosh",3.1),("tick",3.7),("tick",4.4),("dull-thud",5.05),("tick",5.6),("fast-whoosh",6.6),("pop",7.0),("tick",7.8),("tick",9.6),("pop",9.95),("pop",11.6),("fast-whoosh",13.0),("pop",13.2),("pop",13.4),("pop",13.8),("pop",14.2),("pop",14.55),("pop",14.85),("pop",15.1)],
 "13": [("fast-whoosh", 0.15), ("pop", 0.6), ("tick", 1.6), ("tick", 2.05), ("tick", 2.5), ("dull-thud", 4.5), ("tick", 4.85), ("pop", 5.8), ("tick", 6.8),
        ("pop", 8.6), ("fast-whoosh", 8.9), ("tick", 9.9), ("pop", 11.4), ("fast-whoosh", 11.95), ("pop", 12.8), ("fast-whoosh", 14.4), ("pop", 15.2), ("fast-whoosh", 16.0),
        ("fast-whoosh", 17.3), ("pop", 17.5), ("pop", 17.9), ("pop", 18.35), ("pop", 18.8), ("pop", 19.2), ("pop", 19.55), ("pop", 19.85)],
 "01": [("fast-whoosh",2.5),("pop",3.3),("tick",4.1),("fast-whoosh",5.08),("pop",5.9),("pop",6.3),("tick",7.1),("fast-whoosh",7.92),("pop",8.7),("tick",9.85),("fast-whoosh",11.1),("fast-whoosh",12.0),("pop",13.2),("dull-thud",14.4),("pop",15.0),("pop",15.15),("pop",15.3),("fast-whoosh",16.2),("pop",16.8),("pop",18.0),("fast-whoosh",18.95),("dull-thud",19.1),("notification-ding",19.5),("pop",19.3),("pop",19.75),("pop",20.2),("pop",20.55),("pop",20.85),("pop",21.1)],
 "12": [("pop",0.2),("tick",2.0),("pop",2.7),("pop",4.2),("fast-whoosh",6.3),("pop",7.2),("tick",8.95),("fast-whoosh",9.4),("pop",10.5),("tick",12.0),("fast-whoosh",12.3),("pop",13.62),("tick",15.3),("pop",15.6),("dull-thud",17.9),("fast-whoosh",18.6),("pop",19.6),("pop",20.2),("fast-whoosh",21.1),("dull-thud",21.2),("notification-ding",21.6),("pop",21.6),("pop",22.05),("pop",22.5),("pop",22.85),("pop",23.15),("pop",23.4)],
 "06": [("pop",0.2),("pop",3.0),("tick",4.05),("tick",5.0),("pop",5.95),("fast-whoosh",6.3),("tick",6.65),("tick",7.0),("dull-thud",8.45),("tick",8.6),("fast-whoosh",8.95),("tick",9.5),("tick",10.0),("pop",10.3),("fast-whoosh",11.6),("pop",12.02),("pop",13.4),("tick",13.9),("tick",14.3),("tick",14.7),("tick",15.1),("fast-whoosh",15.3),("dull-thud",15.4),("notification-ding",15.8),("pop",15.74),("pop",16.19),("pop",16.64),("pop",16.99),("pop",17.29),("pop",17.54)],
 "09": [("fast-whoosh",0.15),("dull-thud",0.55),("tick",2.6),("fast-whoosh",3.1),("pop",4.1),("pop",4.75),("fast-whoosh",6.3),("dull-thud",7.0),("pop",8.85),("tick",10.1),("fast-whoosh",11.0),("pop",12.05),("fast-whoosh",13.1),("pop",14.35),("fast-whoosh",14.8),("dull-thud",15.0),("notification-ding",15.4),("pop",15.38),("pop",15.83),("pop",16.28),("pop",16.63),("pop",16.93),("pop",17.18)],
 "11": [("pop",0.2),("dull-thud",2.64),("tick",3.0),("tick",3.3),("pop",3.5),("fast-whoosh",4.1),("pop",4.9),("pop",5.55),("dull-thud",5.9),("tick",6.2),("pop",7.0),("dull-thud",7.8),("tick",8.0),("pop",8.7),("pop",9.5),("tick",10.7),("fast-whoosh",11.6),("dull-thud",13.0),("tick",13.2),("tick",13.4),("dull-thud",14.9),("fast-whoosh",16.9),("notification-ding",17.6),("pop",17.58),("pop",18.03),("pop",18.48),("pop",18.83),("pop",19.13),("pop",19.38)],
 "02": [("fast-whoosh",0.25),("pop",0.5),("pop",0.75),("pop",1.0),("pop",1.25),("tick",1.8),("dull-thud",4.4),("fast-whoosh",6.15),("pop",6.3),("pop",6.5),("pop",6.7),("pop",6.9),("pop",7.0),("pop",7.3),("pop",7.6),("fast-whoosh",8.0),("pop",8.4),("tick",9.3),("fast-whoosh",10.0),("pop",10.3),("pop",10.4),("pop",10.8),("pop",11.2),("pop",11.55),("pop",11.85),("pop",12.1)],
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
