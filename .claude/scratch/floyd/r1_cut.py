import subprocess, os, json, shutil
H = os.path.expanduser("~")
J = H + "/Downloads/editonny/2026-11-12-floyd-jaguare"
R = J + "/r1"
FPS = 30
D_FALA = 24.4667
N1, N2, N3 = 132, 240, 275           # face 0-4.4 / decorado 4.4-12.4 / maquete 12.4-21.55
START4 = 647                          # frame do bloco CTA (21.567s)
N4 = 764 - (N1 + N2 + N3)             # total 764 frames = 25.467s
D = 764 / FPS
CX, CY, CW = 160, 60, 760
CH = round(CW * 373 / 210)
def clip(idx, a, b, speed=1.0, n=None):
    s = f"[{idx}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{speed},setsar=1,fps=30"
    return s
f = []
# base
f.append(f"[0:v]trim=start_frame=0:end_frame={N1},setpts=PTS-STARTPTS,setsar=1,fps=30[v1]")
# decorado 240 frames: cozinha 10.6-14.0 @0.85 (4.0s) + sala 15.2-17.4 + 22.6-24.4
f.append("[1:v]trim=10.6:14.0,setpts=(PTS-STARTPTS)/0.85,setsar=1,fps=30,trim=end_frame=120[d1]")
f.append("[1:v]trim=15.2:17.4,setpts=PTS-STARTPTS,setsar=1,fps=30[d2]")
f.append("[1:v]trim=22.6:24.4,setpts=PTS-STARTPTS,setsar=1,fps=30[d3]")
f.append(f"[d1][d2][d3]concat=n=3:v=1:a=0,fps=30,trim=end_frame={N2},setpts=PTS-STARTPTS[v2]")
# maquete 275 frames: 9399, 9401, 9400 @0.8 speed (slow 1.25x)
f.append("[1:v]trim=4.0:7.2,setpts=PTS-STARTPTS,setsar=1,fps=30[m1]")
f.append("[1:v]trim=18.0:21.2,setpts=PTS-STARTPTS,setsar=1,fps=30[m2]")
f.append("[1:v]trim=7.4:10.2,setpts=PTS-STARTPTS,setsar=1,fps=30[m3]")
f.append(f"[m1][m2][m3]concat=n=3:v=1:a=0,fps=30,trim=end_frame={N3},setpts=PTS-STARTPTS[v3]")
f.append(f"[0:v]trim=start_frame={START4},setpts=PTS-STARTPTS,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2,trim=end_frame={N4},setpts=PTS-STARTPTS[v4]")
f.append(f"[v1][v2][v3][v4]concat=n=4:v=1:a=0,setsar=1[bg]")
# story
f.append("[0:v]setsar=1,fps=30,setpts=PTS-STARTPTS[fv]")
f.append(f"[fv]crop={CW}:{CH}:{CX}:{CY},scale=210:373:flags=lanczos,format=rgba[p]")
f.append("[5:v]format=gray,setsar=1[m];[p][m]alphamerge[ph]")
f.append("[ph]pad=270:420:30:24:color=black@0,rotate=-4*PI/180:c=none:ow=270:oh=420[rot]")
f.append("[rot]split[r1][r2];[r2]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.5,boxblur=14[sh]")
T0, T1 = N1 / FPS, (N1 + N2 + N3) / FPS
f.append(f"[bg][sh]overlay=x=14:y=920:enable='between(t,{T0},{T1})'[b1];[b1][r1]overlay=x=10:y=904:enable='between(t,{T0},{T1})',format=yuv420p[v]")
S = J + "/sdr"
MASK = "color=c=black:s=210x373:r=30,format=gray,geq=lum='255*clip(31.5-hypot(max(0,max(31-X,X-178)),max(0,max(31-Y,Y-341))),0,1)'"
cmd = ["ffmpeg", "-y", "-v", "error", "-i", R + "/edit/fala.mp4", "-i", S + "/IMG_9389.mp4", "-i", S + "/IMG_9399.mp4", "-i", S + "/IMG_9401.mp4", "-i", S + "/IMG_9400.mp4"] + ["-f", "lavfi", "-i", MASK] + \
      ["-filter_complex", ";".join(f), "-map", "[v]", "-map", "0:a", "-af", f"apad=whole_dur={D}", "-t", f"{D:.4f}", "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-c:a", "aac", "-b:a", "192k", R + "/edit/cut.mp4"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("rc", r.returncode, r.stderr[-1500:])
json.dump({"dur": round(D, 4)}, open(R + "/dur.json", "w"))
json.dump(dict(fps=30.0, fps_str="30", width=1080, height=1920, duration=round(D, 4), frames=764, video="cut.mp4",
  segments=[dict(id="r001", source="raw", src_start=0, src_end=round(D, 4), out_start=0, out_end=round(D, 4))]), open(R + "/edit/cut_timeline.json", "w"))
shutil.copy(R + "/edit/transcripts/fala.json", R + "/edit/transcripts/cut.json")
print("ok", D, N4)
