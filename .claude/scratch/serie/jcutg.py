import json, subprocess, os
import sys; J = os.path.expanduser("~/Downloads/editonny/2026-11-09-" + sys.argv[1])
W = json.load(open(J + "/edit0/transcripts/corretor.json"))["words"]
# keep speech, drop gaps > 0.5s
segs = []; a = max(0, W[0]["start"] - 0.12); prev = W[0]
for w in W[1:]:
    if w["start"] - prev["end"] > 0.5:
        segs.append((a, prev["end"] + 0.15)); a = w["start"] - 0.12
    prev = w
segs.append((a, min(prev["end"] + 0.6, 71.6)))
out = 0; M = []
for s, e in segs: M.append((s, e, out)); out += e - s
def nt(t):
    for s, e, o in M:
        if s - 0.2 <= t <= e + 0.2: return round(o + max(0, t - s), 2)
    return None
os.makedirs(J + "/edit", exist_ok=True)
f = []
for i, (s, e) in enumerate(segs):
    f.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS,crop=1080:1760:0:160,scale=1178:1920,crop=1080:1920,setsar=1[v{i}];[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={e-s-0.03:.3f}:d=0.03[a{i}]")
f.append("".join(f"[v{i}][a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v][ca];[ca]highpass=f=80,afftdn=nf=-25,loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]")
r = subprocess.run(["ffmpeg", "-y", "-i", J + "/raw/corretor.mp4", "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-g", "30", "-c:a", "aac", "-b:a", "192k", J + "/edit/corretor_cut.mp4"], capture_output=True, text=True)
print("cut", r.returncode, r.stderr[-300:] if r.returncode else "", "dur", round(out, 2), "segs", len(segs))
print(" ".join(f"{w['text']}@{nt(w['start'])}" for w in W))
json.dump(dict(dur=round(out, 2)), open(J + "/dur.json", "w"))
