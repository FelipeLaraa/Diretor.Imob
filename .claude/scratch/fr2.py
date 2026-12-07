"""Floyd rodada 2: frases 3D atras do corretor, com teste de leitura.
uso: python fr2.py <job> <stage>   stage = cut | place | final
"""
import json, os, sys, subprocess, glob, re
import numpy as np

J0 = os.path.expanduser("~/Downloads/editonny/2026-11-18-floyd-r2")
E = os.path.expanduser("~/.local/share/editonny/engine")
P0 = os.path.expanduser("~/Downloads/editonny/2026-11-18-floyd-teste3d/project")
SCR = glob.glob("/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch")[0]
OUTW = "/mnt/c/Users/Felipe/Downloads"

JOBS = {
 "stand": dict(src="/mnt/c/Users/Felipe/Downloads/floyd2/IMG_9471.MOV", sdr=os.path.expanduser("~/Downloads/editonny/2026-11-18-floyd-teste3d/raw/sdr.mp4"),
   segs=[(1.7, 23.9)], out="Floyd-R2-BlackFriday.mp4",
   # (anchor word, approx cut time, lines[(text, color, size)], hold)
   phrases=[("Black", 1.0, [("BLACK", "gold", 250), ("FRIDAY", "navy", 250)], 2.6),
            ("Somente", 5.2, [("SÓ ATÉ O", "gold", 150), ("FIM DO MÊS", "navy", 180)], 2.2),
            ("pagando", 8.9, [("PAGA", "navy", 300)], 0.9),
            ("Todas", 9.8, [("TODAS AS", "gold", 170), ("ENTRADAS", "navy", 205)], 1.8),
            ("R$800", 12.5, [("ATO DE", "gold", 150), ("R$ 800", "navy", 290)], 2.4),
            ("chama", 16.5, [("ME", "gold", 200), ("CHAMA", "navy", 280), ("@NO DIRECT", "", 0)], 5.2)]),
 "tour": dict(src="/mnt/c/Users/Felipe/Downloads/floyd2/IMG_9468.MOV", sdr=J0 + "/tour/raw/sdr.mp4",
   segs=[(1.4, 30.2), (31.5, 42.0), (43.3, 48.9), (50.2, 60.1)], out="Floyd-R2-Tour.mp4", photo="/tmp/cli_card.png", ph_xy=(560, 470), ph_t=(0.55, 2.6),
   phrases=[("Olha", 0.1, [("OLHA O QUE", "gold", 140), ("ELE COMPROU", "navy", 150)], 2.4),
            ("fluxo", 4.8, [("35× DE", "gold", 150), ("R$ 100", "navy", 290), ("@SEM ANUAIS · SEM CHAVES", "", 0)], 2.0),
            ("entrada", 7.1, [("ATO DE", "gold", 150), ("R$ 800", "navy", 290)], 2.4),
            ("integrado", 14.0, [("COZINHA", "navy", 220), ("INTEGRADA", "gold", 170)], 2.2),
            ("bancada.", 20.9, [("CABE", "gold", 160), ("BANCADA", "navy", 220)], 1.8),
            ("cochilão", 27.7, [("COCHILÃO", "navy", 220), ("APROVADO", "gold", 170)], 2.0),
            ("closet,", 38.1, [("VIRA", "gold", 160), ("CLOSET", "navy", 250)], 2.0),
            ("super", 43.8, [("SUPER", "gold", 160), ("ESPAÇOSO", "navy", 220)], 1.8),
            ("chama", 52.8, [("ME", "gold", 200), ("CHAMA", "navy", 280), ("@NO DIRECT", "", 0)], 3.0)]),
}

JOBS["tour60"] = dict(JOBS["tour"])
JOBS["stand60"] = dict(JOBS["stand"])

def sh(cmd, **k):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, **k)
    if r.returncode: print("ERR", cmd[:120], r.stderr[-600:])
    return r

def words(J):
    return json.load(open(J + "/edit/transcripts/cut.json"))["words"]

def stage_cut(name, c):
    J = J0 + "/" + name; os.makedirs(J + "/edit", exist_ok=True)
    f = []
    for i, (a, b) in enumerate(c["segs"]):
        f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.04:.3f}:d=0.04[a{i}]")
    n = len(c["segs"])
    f.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca];[ca]loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]")
    sh(f'ffmpeg -y -i "{c["sdr"]}" -filter_complex "{";".join(f)}" -map "[cv]" -map "[a]" -r 30 -c:v libx264 -crf 16 -preset fast -g 30 -keyint_min 30 -c:a aac -b:a 192k {J}/edit/cut.mp4')
    D = round(sum(b - a for a, b in c["segs"]), 3)
    json.dump(dict(fps=30.0, fps_str="30", width=1080, height=1920, duration=D, frames=int(D * 30), video="cut.mp4",
                   segments=[dict(id="r001", source="raw", src_start=0, src_end=D, out_start=0, out_end=D)]), open(J + "/edit/cut_timeline.json", "w"))
    sh(f"cd {E} && uv run python helpers/transcribe.py {J}/edit/cut.mp4 --edit-dir {J}/edit --language pt --no-prompt --force")
    sh(f"cd {E} && uv run python helpers/align_words.py {J}/edit")
    sh(f"cd {E} && uv run python helpers/captions.py --edit-dir {J}/edit --from cut --max-words 3")
    sh(f"rm -rf {J}/project; cp -r {P0} {J}/project; rm -rf {J}/project/renders/* {J}/project/assets/person.* {J}/project/compositions/scenes/*.html")
    r = sh(f"cd {J}/project && python3 tools/person_cutout.py --edit {J}/edit --start 0 --end {D}")
    print(name, "D", D, r.stdout[-200:])
    w = words(J); print(" ".join(f"{x['text']}@{x['start']:.1f}" for x in w))

def coverage(alpha, y0, h):
    band = alpha[max(0, y0):min(1920, y0 + h), :]
    return float((band > 128).mean()) if band.size else 1.0

def stage_place(name, c):
    J = J0 + "/" + name; w = words(J); D = json.load(open(J + "/edit/cut_timeline.json"))["duration"]
    plan = []
    for anchor, approx, lines, hold in c["phrases"]:
        cand = [x for x in w if x["text"].strip().lower().startswith(anchor.lower().rstrip(".,"))]
        t = min(cand, key=lambda x: abs(x["start"] - approx))["start"] if cand else approx
        t = round(max(0.1, t - 0.12), 2)
        h = int(sum(s * 0.92 for _, _, s in lines if s)) + 20
        # alpha frames across the phrase
        frames = []
        for k in range(5):
            tt = min(D - 0.05, t + k * hold / 4)
            png = f"/tmp/a_{name}.png"
            sh(f'ffmpeg -v error -y -c:v libvpx-vp9 -ss {tt:.2f} -i {J}/project/assets/person.webm -frames:v 1 -vf "alphaextract,format=gray" {png}')
            import cv2
            a = cv2.imread(png, cv2.IMREAD_GRAYSCALE)
            if a is not None: frames.append(a)
        alpha = np.maximum.reduce(frames) if frames else np.zeros((1920, 1080), np.uint8)
        rows = np.where((alpha > 128).any(axis=1))[0]
        head = int(rows.min()) if len(rows) else 700
        # prefer: text block whose bottom sits just below the top of the head (passes behind only the head)
        best = None
        for y in range(160, 1330 - h, 10):
            cov = coverage(alpha, y, h)
            score = cov * 4 + abs((y + h) - (head + 140)) / 900
            if cov <= 0.10 and (best is None or score < best[0]): best = (score, y, cov)
        if best is None:
            y = min(range(160, max(170, 1330 - h), 10), key=lambda yy: coverage(alpha, yy, h)); best = (0, y, coverage(alpha, y, h))
        plan.append(dict(t=t, hold=hold, lines=lines, y=best[1], cov=round(best[2], 3), head=head))
        print(f"{name} {lines[0][0]:<12} t={t:5.2f} y={best[1]} cov={best[2]:.2f} head={head}")
    json.dump(plan, open(J + "/plan.json", "w"), ensure_ascii=False)

def scene(name, D, plan):
    css = open(SCR + "/f3d.html", encoding="utf-8").read()
    css = css[css.index("<style>"):css.index("</style>") + 8]
    html, js = "", ""
    for i, p in enumerate(plan):
        y = p["y"]; t = p["t"]; z = t + p["hold"]
        ids = []
        for k, (txt, col, size) in enumerate(p["lines"]):
            if txt.startswith("@") and "·" in txt:
                for side, part in zip(("left:40px", "right:40px"), [s.strip() for s in txt[1:].split("·")]):
                    sid = f"p{i}s{side[0]}"
                    html += f'<div class="lbl" id="{sid}" style="{side};top:1010px;font-size:54px;letter-spacing:5px;background:#F2B33D;color:#0D2238;padding:10px 22px;opacity:0">{part}</div>'
                    js += f'tl.fromTo("#{sid}",{{opacity:0,y:24,filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.55,ease:"expo.out"}},{t + 0.6 + (0.15 if side[0] == "r" else 0)});'
                    ids.append("#" + sid)
                continue
            if txt.startswith("@"):
                p["ly"] = y + 70; continue
                html += f'<div class="lbl" id="p{i}s" style="left:0;right:0;margin:0 auto;width:fit-content;top:{y + 110}px;font-size:46px;letter-spacing:6px;background:#F2B33D;color:#0D2238;opacity:0">{txt[1:]}</div>'
                js += f'tl.fromTo("#p{i}s",{{opacity:0,y:24,filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.55,ease:"expo.out"}},{t + 0.6});'
                ids.append(f"#p{i}s"); continue
            lid = f"p{i}l{k}"; ids.append("#" + lid)
            letters = "".join(f'<span class="ch">{ch if ch != " " else "&nbsp;"}</span>' for ch in txt)
            html += f'<div class="w3 {col}" id="{lid}" style="top:{y}px;font-size:{size}px;opacity:0">{letters}</div>'
            y += int(size * 0.92)
            st = t + k * 0.28
            js += f'tl.set("#{lid}",{{opacity:1}},{st});document.querySelectorAll("#{lid} .ch").forEach((s,j)=>tl.fromTo(s,{{y:46,opacity:0,filter:"blur(10px)"}},{{y:0,opacity:1,filter:"blur(0px)",duration:.7,ease:"expo.out",immediateRender:false}},{st}+j*.03));'
        js += f'tl.to([{",".join(repr(x) for x in ids)}],{{z:50,duration:{p["hold"]:.2f},ease:"sine.inOut"}},{t + 0.3});'
        js += f'tl.to([{",".join(repr(x) for x in ids)}],{{opacity:0,y:-30,filter:"blur(8px)",duration:.35,ease:"power2.in"}},{min(z, D - 0.3):.2f});'
    return f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><title>fr2</title></head><body>
<template id="fr2-template">{css}
<div id="f3-root" data-composition-id="fr2" data-width="1080" data-height="1920" data-duration="{D}">{html}</div>
<script>(function(){{const tl=gsap.timeline({{paused:true}});{js}window.__timelines["fr2"]=tl;}})();</script>
</template></body></html>'''

FIXW = {"a Tuzinho,": "o ato,", "a Tuzinho": "o ato", "A Tuzinho": "o ato", "Tuzinho,": "atozinho,", "A Tuzinho": "atozinho", "esperei": "espaçoso", "que é um fluxo": "quer um fluxo", "R$800": "R$ 800", "R$800,": "R$ 800,"}
def fix(s):
    for a, b in FIXW.items(): s = s.replace(a, b)
    return s
def ass(J, D, plan):
    caps = json.load(open(J + "/edit/captions.json"))
    items = caps["cues"]
    busy = [(p["t"], p["t"] + p["hold"]) for p in plan]
    def ts(s): return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"
    out = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: C,Oswald,150,&H00FFFFFF,&H00FFFFFF,&H0038220D,&H64000000,-1,0,0,0,100,100,0,0,1,9,3,5,40,40,0,1", "", "[Events]",
           "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    out.insert(out.index("[Events]") - 1, "Style: L,Barlow Condensed ExtraBold,60,&H0038220D,&H0038220D,&H003DB3F2,&H003DB3F2,-1,0,0,0,100,100,4,0,3,14,0,5,40,40,0,1")
    for p in plan:
        for txt, col, size in p["lines"]:
            if txt.startswith("@") and "ly" in p:
                out.append(f"Dialogue: 1,{ts(p['t'] + 0.6)},{ts(min(p['t'] + p['hold'], D))},L,,0,0,0,,{{\pos(540,{p['ly']})\fad(120,150)}}{txt[1:]}")
    for c in items:
        a = c.get("start", c.get("t0")); b = c.get("end", c.get("t1")); tx = c.get("text") or " ".join(x.get("text", "") for x in c.get("words", []))
        if a is None or not tx: continue
        out.append(f"Dialogue: 0,{ts(a)},{ts(min(b, D))},C,,0,0,0,,{{\\pos(540,1420)}}{fix(tx).upper()}")
    open(J + "/cap.ass", "w", encoding="utf-8").write("\n".join(out))

def stage_final(name, c):
    J = J0 + "/" + name; P = J + "/project"; D = json.load(open(J + "/edit/cut_timeline.json"))["duration"]
    plan = json.load(open(J + "/plan.json"))
    os.makedirs(P + "/compositions/scenes", exist_ok=True)
    open(P + "/compositions/scenes/fr2.html", "w", encoding="utf-8").write(scene(name, D, plan))
    d = json.load(open(P + "/project.json")); d["title"] = "floyd r2 " + name; d["edit"] = "../edit"; d["captions"]["enabled"] = False
    snd = []
    for p in plan:
        snd += [dict(file="assets/sfx/fast-whoosh.wav", at=p["t"] + 0.05, db=-21), dict(file="assets/sfx/dull-thud.wav", at=p["t"] + 0.45, db=-18)]
    d["sounds"] = [s for s in snd if s["at"] < D - 0.2]
    d["scenes"] = [{"file": "compositions/scenes/fr2.html", "start": 0, "end": D}]
    json.dump(d, open(P + "/project.json", "w"), ensure_ascii=False, indent=2)
    ass(J, D, plan)
    r = sh(f"cd {P} && python3 build.py compose && python3 build.py hf render --quality delivery --output renders/txt.mp4")
    print(r.stdout[-300:])
    fontdir = P + "/assets/fonts"
    PH = ""
    if c.get("photo"):
        (x, yy), (a0, a1) = c["ph_xy"], c["ph_t"]
        PH = f"[ov];movie={c['photo']}[ph];[ov][ph]overlay=x={x}:y={yy}:enable='between(t,{a0},{a1})'"
    sh(f'cd {P} && ffmpeg -y -i renders/txt.mp4 -c:v libvpx-vp9 -i assets/person.webm -filter_complex "[1:v]format=yuva420p,split[pc][pa];[pa]alphaextract,tmix=frames=3,gblur=sigma=1.2[pm];[pc][pm]alphamerge[p];[0:v][p]overlay=0:0:shortest=1{PH},ass={J}/cap.ass:fontsdir={fontdir},format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 160k -movflags +faststart {OUTW}/{c["out"]}')
    O = "/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/5158c620-bddb-43a4-b93c-467425d21f1f/scratchpad"
    sh(f'ffmpeg -v error -y -i {OUTW}/{c["out"]} -vf "fps=1,scale=150:-1,tile=10x6" -frames:v 1 {O}/{name}_r2.jpg')
    print("ok", c["out"])

if __name__ == "__main__":
    name, stage = sys.argv[1], sys.argv[2]
    {"cut": stage_cut, "place": stage_place, "final": stage_final}[stage](name, JOBS[name])
