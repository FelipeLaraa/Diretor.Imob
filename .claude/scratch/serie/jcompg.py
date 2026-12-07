import subprocess, os, json
import sys; J = os.path.expanduser("~/Downloads/editonny/2026-11-09-" + sys.argv[1])
DEC = "/mnt/c/Users/Felipe/Downloads/Video Decorado Atmosfera Jaguaré.mp4"
D = json.load(open(J + "/dur.json"))["dur"]
PL = {
 "erros": (8.0, 53.5, [(14, 4.4, 0), (17, 3.5, 0), (21, 3.1, 0), (38, 6, 1), (48, 5.5, 1), (21, 6, 1), (41, 5.6, 1), (7.5, 3.5, 0), (28, 3.2, 0), (41.0, 4.7, 1)]),
 "umdia": (2.9, 43.9, [(7.0, 6.5, 0), (10.0, 0.9, 0), (28.0, 5.5, 0), (33.0, 0.2, 0), (21, 6.9, 1), (38.5, 3.0, 0), (21.0, 3.0, 0), (48, 6, 1), (41, 7.2, 1), (53.5, 1.8, 0)]),
 "surpresas": (2.9, 55.4, [(7.0, 6.5, 0), (10.0, 1.5, 0), (28.0, 4.7, 0), (21, 6.7, 1), (38.5, 3.0, 0), (21.0, 2.6, 0), (48, 6.6, 1), (41, 6.4, 1), (21.0, 7.0, 1), (38.0, 5.5, 1), (53.5, 2.0, 0)]),
}
T0, T1, B = PL[sys.argv[1]]
f = []
for i, (a, d, bl) in enumerate(B):
    x = f"[1:v]trim={a}:{a+d},setpts=PTS-STARTPTS,delogo=x=128:y=383:w=226:h=80,scale=1088:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=30"
    if bl: x += ",gblur=sigma=28,eq=brightness=-0.18:saturation=0.8"
    f.append(x + f"[b{i}]")
f.append("".join(f"[b{i}]" for i in range(len(B))) + f"concat=n={len(B)}:v=1:a=0,trim=0:{T1-T0},setpts=PTS-STARTPTS+{T0}/TB[bg]")
# bolha redonda do corretor (rosto), 360px, borda branca
f.append("[0:v]split[a][a2]")
f.append("[a2]crop=1080:1080:0:330,scale=300:300,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='if(lt(hypot(X-150,Y-150),146),255,0)'[bub]")
f.append("color=c=white:s=316x316:r=30,format=yuva420p,geq=lum=255:cb=128:cr=128:a='if(lt(hypot(X-158,Y-158),158),255,0)'[ring]")
f.append(f"[bg][ring]overlay=32:992:shortest=0[bg2];[bg2][bub]overlay=40:1000[bgb]")
f.append(f"[a][bgb]overlay=0:0:enable='between(t,{T0},{T1})':eof_action=pass,format=yuv420p[v]")
r = subprocess.run(["ffmpeg", "-y", "-i", J + "/edit/corretor_cut.mp4", "-i", DEC, "-filter_complex", ";".join(f), "-map", "[v]", "-map", "0:a", "-t", str(D), "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-c:a", "copy", J + "/edit/cut.mp4"], capture_output=True, text=True)
print("comp", r.returncode, r.stderr[-600:] if r.returncode else "", D)
