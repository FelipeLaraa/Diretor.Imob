import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(HERE + "/pvseg.py", encoding="utf-8").read())
J = os.path.expanduser("~/Downloads/editonny/2026-11-10-preview-final")
DEC = "/mnt/c/Users/Felipe/Downloads/Video Decorado Atmosfera Jaguaré.mp4"
st, D = starts()
ROOM = {"sala": 22.0, "mesa": 20.0, "varanda": 11.0, "varanda2": 11.0}
# tipo: (inicio no decorado, blur)
MOV = {"decA": (38.0, 1), "dec1": (48.0, 1), "dec2": (21.0, 1), "dec3": (41.0, 1), "dec4": (24.0, 1), "metro": (46.0, 1), "tvar": (7.2, 0), "tbel": (28.0, 0), "tsala": (20.0, 0), "vendas": (41.0, 1)}
# frames fixos dos comodos
for k, t in ROOM.items():
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", DEC, "-frames:v", "1", "-vf", "delogo=x=128:y=383:w=226:h=80,scale=2160:3840:flags=lanczos", f"{J}/edit/room_{k}.png"], check=True)
inputs = ["-i", J + "/edit/corretor_cut.mp4", "-i", DEC, "-c:v", "libvpx-vp9", "-i", J + "/project/assets/person.webm"]
idx = {}
for k in ROOM:
    idx[k] = 3 + len(idx); inputs += ["-loop", "1", "-framerate", "30", "-i", f"{J}/edit/room_{k}.png"]
inputs += ["-framerate", "30", "-loop", "1", "-i", "/tmp/st_frame.png"]; FR = 3 + len(ROOM)
f = []; per = []; story = []
F0 = lambda i: round(st[i]*30); F1 = lambda i: round((st[i]+SEGS[i][2]-SEGS[i][1])*30)
W = lambda i: (F0(i)/30-0.001, F1(i)/30-0.001)
for i, (s, a, b, ty) in enumerate(SEGS):
    d = b - a; n = int(round(d * 30)) + 6
    if ty in ROOM:
        f.append(f"[{idx[ty]}:v]trim=end_frame={n},setpts=PTS-STARTPTS,zoompan=z='1.02+0.0005*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,gblur=sigma=5,eq=brightness=-0.03,setsar=1,format=yuv420p[b{i}]")
        per.append(W(i))
    elif ty in MOV:
        t, bl = MOV[ty]
        x = f"[1:v]trim={t}:{t+d+0.2},setpts=PTS-STARTPTS,delogo=x=128:y=383:w=226:h=80,scale=1088:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=30"
        if bl: x += ",gblur=sigma=28,eq=brightness=-0.18:saturation=0.8"
        f.append(x + f",format=yuv420p[b{i}]")
        if not ty.startswith("t"): story.append(W(i))
    else:
        col = "0x0f3a6e" if ty == "blue" else "0x0a1420"
        f.append(f"color=c={col}:s=1080x1920:r=30:d={d+0.2},setsar=1,format=yuv420p[b{i}]")
        if ty == "blue": story.append(W(i))
f[:] = [c.replace(f"format=yuv420p[b{i}]", f"trim=end_frame={F1(i)-F0(i)},setpts=PTS-STARTPTS,format=yuv420p[b{i}]") for i, c in enumerate(f)]
f.append("".join(f"[b{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[bg]")
en = lambda L: "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in L)
# Story limpo
CW, CX, CY = 600, 140, 340; CH = int(CW * 373 / 210)
f.append(f"[0:v]crop={CW}:{CH}:{CX}:{CY},scale=210:373,format=rgba[p];[{FR}:v]alphaextract[m];[p][m]alphamerge[ph];[ph]pad=270:420:30:24:color=black@0,rotate=-4*PI/180:c=none:ow=270:oh=420[rot];[rot]split[r1][r2];[r2]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.5,boxblur=14[sh]")
f.append(f"[bg][sh]overlay=x=14:y=920:enable='{en(story)}'[b1];[b1][r1]overlay=x=10:y=904:enable='{en(story)}'[b2]")
# corretor recortado dentro do comodo
f.append(f"[2:v]format=yuva420p,eq=saturation=0.95[pp];[b2][pp]overlay=0:0:enable='{en(per)}':eof_action=pass,format=yuv420p[v]")
r = subprocess.run(["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(f), "-map", "[v]", "-map", "0:a", "-t", str(D), "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-c:a", "copy", J + "/edit/cut.mp4"], capture_output=True, text=True)
print("comp", r.returncode, r.stderr[-900:], D, "starts", [round(x, 2) for x in st])
