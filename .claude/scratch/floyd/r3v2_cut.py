import subprocess, os, json, shutil
H = os.path.expanduser("~")
J = H + "/Downloads/editonny/2026-11-12-floyd-jaguare"
R = J + "/r3v2"
SL = H + "/Downloads/editonny/marcas/floyd-jaguare/estaticos/reel"
FPS = 30
XF = 5                       # frames de transicao (xfade)
N1 = 143                     # face 0-4.77
NT = 146                     # tour 4.77-9.63 (porta 60 / sala 57 / cozinha 29)
B1 = N1 + NT                 # 289 = 9.633s -> reel-mapa
NS1 = 85                     # reel-mapa 9.63-12.47
B2 = B1 + NS1                # 374
NS2 = 127                    # reel-800 12.47-16.7
B3 = B2 + NS2                # 501 = 16.7s -> CTA
TOTAL = 544                  # 18.133s (17.63 de fala + 0.5 de respiro)
N4 = TOTAL - B3              # 43
D = TOTAL / FPS
CX, CY, CW = 160, 60, 760
CH = round(CW * 373 / 210)
SYNC = "settb=1/30,fps=30,setsar=1,format=yuv420p"
f = []
F0, F1 = 101, 125   # flash do decorado (sala TV+janela) em 3.36-4.16
f.append(f"[0:v]trim=start_frame=0:end_frame={F0},setpts=PTS-STARTPTS,setsar=1,fps=30[v1a]")
f.append(f"[1:v]trim=9.0:9.8,setpts=PTS-STARTPTS,setsar=1,huesaturation=colors=b+c:saturation=-1:strength=10,fps=30,trim=end_frame={F1-F0},setpts=PTS-STARTPTS[v1f]")
f.append(f"[0:v]trim=start_frame={F1}:end_frame={N1},setpts=PTS-STARTPTS,setsar=1,fps=30[v1b]")
f.append("[v1a][v1f][v1b]concat=n=3:v=1:a=0[v1]")
f.append("[1:v]trim=0.0:2.0,setpts=PTS-STARTPTS,setsar=1,huesaturation=colors=b+c:saturation=-1:strength=10,fps=30[d1]")
f.append("[1:v]trim=15.2:17.1,setpts=PTS-STARTPTS,setsar=1,huesaturation=colors=b+c:saturation=-1:strength=10,fps=30[d2]")
f.append("[1:v]trim=11.0:13.2,setpts=PTS-STARTPTS,setsar=1,huesaturation=colors=b+c:saturation=-1:strength=10,fps=30[d3]")
f.append(f"[d1][d2][d3]concat=n=3:v=1:a=0,fps=30,trim=end_frame={NT+XF},setpts=PTS-STARTPTS[v2]")
f.append(f"[v1][v2]concat=n=2:v=1:a=0,{SYNC}[A]")
def zm(sec, amt=0.06):
    return f"scale=w='trunc(1080*(1+{amt}*t/{sec})/2)*2':h='trunc(1920*(1+{amt}*t/{sec})/2)*2':eval=frame:flags=bicubic,crop=1080:1920"
f.append(f"[3:v]scale=886:1574:flags=lanczos,pad=1080:1920:164:120:color=0x0C2237,fps=30,setpts=PTS-STARTPTS,trim=end_frame={NS1+XF},setpts=PTS-STARTPTS,{zm(NS1/FPS, 0.03)},{SYNC}[S1]")
f.append(f"[4:v]fps=30,setpts=PTS-STARTPTS,trim=end_frame={NS2+XF},setpts=PTS-STARTPTS,{zm(NS2/FPS)},{SYNC}[S2]")
f.append(f"[0:v]trim=start_frame={B3},setpts=PTS-STARTPTS,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=3,trim=end_frame={N4},setpts=PTS-STARTPTS,{SYNC}[C]")
T = XF / FPS
f.append(f"[A][S1]xfade=transition=fade:duration={T:.4f}:offset={B1/FPS:.4f}[x1]")
f.append(f"[x1][S2]xfade=transition=fade:duration={T:.4f}:offset={B2/FPS:.4f}[x2]")
f.append(f"[x2]trim=end_frame={B3},setpts=PTS-STARTPTS[x2t]")
f.append("[x2t][C]concat=n=2:v=1:a=0[bg]")
# story: o proprio video do Floyd em sincronia, do tour ate o fim do slide R$ 800 (4.77-16.7)
f.append("[0:v]setsar=1,fps=30,setpts=PTS-STARTPTS[fv]")
f.append(f"[fv]crop={CW}:{CH}:{CX}:{CY},scale=210:373:flags=lanczos,format=rgba[p]")
f.append("[2:v]format=gray,setsar=1[m];[p][m]alphamerge[ph]")
f.append("[ph]pad=270:420:30:24:color=black@0,rotate=-4*PI/180:c=none:ow=270:oh=420[rot]")
f.append("[rot]split[r1][r2];[r2]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.5,boxblur=14[sh]")
T0, T1 = N1 / FPS, B3 / FPS
f.append(f"[bg][sh]overlay=x=14:y=920:enable='between(t,{T0},{T1})'[b1];[b1][r1]overlay=x=10:y=904:enable='between(t,{T0},{T1})',format=yuv420p[v]")
f.append(f"[0:a]apad=whole_dur={D}[a]")
S = J + "/sdr"
MASK = "color=c=black:s=210x373:r=30,format=gray,geq=lum='255*clip(31.5-hypot(max(0,max(31-X,X-178)),max(0,max(31-Y,Y-341))),0,1)'"
cmd = ["ffmpeg", "-y", "-v", "error", "-i", R + "/edit/fala.mp4", "-i", S + "/IMG_9389.mp4", "-f", "lavfi", "-i", MASK,
       "-loop", "1", "-framerate", "30", "-t", "4", "-i", SL + "/reel-mapa.png",
       "-loop", "1", "-framerate", "30", "-t", "5", "-i", SL + "/reel-800.png",
       "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-t", f"{D:.4f}", "-r", "30",
       "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-c:a", "aac", "-b:a", "192k", R + "/edit/cut.mp4"]
r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
print("rc", r.returncode, r.stderr[-1500:])
json.dump(dict(fps=30.0, fps_str="30", width=1080, height=1920, duration=round(D, 4), frames=TOTAL, video="cut.mp4",
  segments=[dict(id="r001", source="raw", src_start=0, src_end=round(D, 4), out_start=0, out_end=round(D, 4))]), open(R + "/edit/cut_timeline.json", "w"))
shutil.copy(R + "/edit/transcripts/fala.json", R + "/edit/transcripts/cut.json")
print("ok", D, N4)
