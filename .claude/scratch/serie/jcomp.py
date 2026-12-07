import subprocess, os, json
J = os.path.expanduser("~/Downloads/editonny/2026-11-09-juros-corretor")
DEC = "/mnt/c/Users/Felipe/Downloads/Video Decorado Atmosfera Jaguaré.mp4"
D = json.load(open(J + "/dur.json"))["dur"]
T0, T1 = 7.6, 56.6  # decorado + bolha nesse intervalo; rosto em tela cheia fora dele
B = [(21.0, 7.5, 1), (38.0, 6.0, 1), (48.0, 6.1, 1), (41.0, 7.3, 1),   # explicacao 7.6-34.5 (blur)
     (6.0, 3.5, 0), (8.5, 3.3, 0), (28.0, 3.5, 0), (41.5, 3.7, 0),      # tour 34.5-48.5
     (21.0, 8.1, 1)]                                                    # vendas/natal 48.5-56.6
f = []
for i, (a, d, bl) in enumerate(B):
    x = f"[1:v]trim={a}:{a+d},setpts=PTS-STARTPTS,delogo=x=128:y=383:w=226:h=80,scale=1088:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=30"
    if bl: x += ",gblur=sigma=28,eq=brightness=-0.18:saturation=0.8"
    f.append(x + f"[b{i}]")
f.append("".join(f"[b{i}]" for i in range(len(B))) + f"concat=n={len(B)}:v=1:a=0,trim=0:{T1-T0},setpts=PTS-STARTPTS+{T0}/TB[bg]")
# bolha redonda do corretor (rosto), 360px, borda branca
f.append("[0:v]split[a][a2]")
f.append("[a2]crop=1080:1080:0:330,scale=360:360,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='if(lt(hypot(X-180,Y-180),176),255,0)'[bub]")
f.append("color=c=white:s=376x376:r=30,format=yuva420p,geq=lum=255:cb=128:cr=128:a='if(lt(hypot(X-188,Y-188),188),255,0)'[ring]")
f.append(f"[bg][ring]overlay=32:1392:shortest=0[bg2];[bg2][bub]overlay=40:1400[bgb]")
f.append(f"[a][bgb]overlay=0:0:enable='between(t,{T0},{T1})':eof_action=pass,format=yuv420p[v]")
r = subprocess.run(["ffmpeg", "-y", "-i", J + "/edit/corretor_cut.mp4", "-i", DEC, "-filter_complex", ";".join(f), "-map", "[v]", "-map", "0:a", "-t", str(D), "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-c:a", "copy", J + "/edit/cut.mp4"], capture_output=True, text=True)
print("comp", r.returncode, r.stderr[-600:] if r.returncode else "", D)
