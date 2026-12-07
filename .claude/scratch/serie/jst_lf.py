import subprocess, os, json, sys
J = os.environ.get("JOB") or os.path.expanduser("~/Downloads/editonny/2026-11-09-" + sys.argv[1])
DEC = "/mnt/c/Users/Felipe/Downloads/Video Decorado Atmosfera Jaguaré.mp4"
D = json.load(open(J + "/dur.json"))["dur"]
exec(open(os.path.dirname(os.path.abspath(__file__)) + "/pl_lf.py").read())
T0, T1, B = PL[sys.argv[1]]
CX, CY, CW = [int(v) for v in os.environ.get("FACE", "240 250 600").split()]
CH = int(CW * 373 / 210)
f = []
for i, (a, d, bl) in enumerate(B):
    x = f"[1:v]trim={a}:{a+d},setpts=PTS-STARTPTS,delogo=x=128:y=383:w=226:h=80,scale=1088:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=30"
    if bl: x += ",gblur=sigma=28,eq=brightness=-0.18:saturation=0.8"
    f.append(x + f"[b{i}]")
f.append("".join(f"[b{i}]" for i in range(len(B))) + f"concat=n={len(B)}:v=1:a=0,trim=0:{T1-T0},setpts=PTS-STARTPTS+{T0}/TB[bg]")
# Story limpo (aprovado 2026-11-10): video com cantos arredondados + sombra, sem moldura/barras/notch
f.append("[0:v]split[a][a2]")
f.append(f"[a2]crop={CW}:{CH}:{CX}:{CY},scale=210:373,format=rgba[p]")
f.append("[2:v]alphaextract[m];[p][m]alphamerge[ph]")
f.append("[ph]pad=270:420:30:24:color=black@0,rotate=-4*PI/180:c=none:ow=270:oh=420[rot]")
f.append("[rot]split[r1][r2];[r2]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.5,boxblur=14[sh]")
f.append("[bg][sh]overlay=x=14:y=920[b1];[b1][r1]overlay=x=10:y=904[bgb]")
f.append(f"[a][bgb]overlay=0:0:enable='between(t,{T0},{T1})':eof_action=pass,format=yuv420p[v]")
lp = lambda p: ["-framerate", "30", "-loop", "1", "-i", p]
r = subprocess.run(["ffmpeg", "-y", "-i", J + "/edit/corretor_cut.mp4", "-i", DEC] + lp("/tmp/st_frame.png") + lp("/tmp/st_mask.png") + lp("/tmp/st_top.png") + ["-filter_complex", ";".join(f), "-map", "[v]", "-map", "0:a", "-t", str(D), "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-c:a", "copy", J + "/edit/cut.mp4"], capture_output=True, text=True)
print("comp", r.returncode, r.stderr[-800:] if r.returncode else "", D)
