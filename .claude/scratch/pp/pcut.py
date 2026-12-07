import subprocess, os, json
H = os.path.expanduser("~")
J = H + "/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor"
S = H + "/Downloads/editonny/marcas/parque-das-perdizes/site"
D = 41.4; FPS = 30; N = round(D * FPS)
# (start_s, kind, photo, x0, effect)
segs = [(0, "g07", None, ""), (7.14, "g09", None, ""), (10.71, "musgo", None, ""), (16.16, "creme", None, ""),
        (21.17, "g07", None, ""), (23.06, "g03", 780, ""), (24.0, "g11", None, ""), (24.6, "g13", 800, ""),
        (25.46, "g05", None, ""), (26.22, "g04", 900, ""), (27.66, "g08", None, ""), (30.61, "g02", None, ""),
        (35.52, "g12", None, ""), (37.78, "g05", None, "")]
bounds = [round(s[0] * FPS) for s in segs] + [N]
inp = []; F = ""; C = ""
for i, (t, k, x0, fx) in enumerate(segs):
    n = bounds[i + 1] - bounds[i]; d = n / FPS
    if k in ("creme", "musgo"):
        inp += ["-f", "lavfi", "-i", f"color=c={"0xefe9dc" if k=="creme" else "0x2c3f22"}:s=1080x1920:r=30"]
        F += f"[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1,fps=30[b{i}];"
    else:
        p = f"{S}/{k}.jpg"
        w, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x", p]).decode().strip().split("x"))
        cw = round(h * 1080 / 1920)
        cx = (w - cw) // 2 if x0 is None else min(x0, w - cw)
        inp += ["-loop", "1", "-framerate", "30", "-i", p]
        pre = f"crop={cw}:{h}:{cx}:0,scale=1080:1920:flags=lanczos,setsar=1"
        if fx == "blur": pre += ",gblur=sigma=30,eq=brightness=-0.2:saturation=0.8"
        z = f"(1+0.06*t/{d:.4f})"
        F += (f"[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,{pre},"
              f"scale=w='trunc(1080*{z}/2)*2':h='trunc(1920*{z}/2)*2':eval=frame:flags=bicubic,crop=1080:1920,setsar=1,fps=30[b{i}];")
    C += f"[b{i}]"
inp += ["-i", J + "/edit/voz.mp3"]
ai = len(segs)
fc = F + f"{C}concat=n={len(segs)}:v=1:a=0,format=yuv420p[v]"
cmd = ["ffmpeg", "-y", "-v", "error"] + inp + ["-filter_complex", fc, "-map", "[v]", "-map", f"{ai}:a", "-t", str(D), "-r", "30",
       "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-c:a", "aac", "-b:a", "192k", J + "/edit/cut.mp4"]
subprocess.check_call(cmd)
json.dump({"dur": D}, open(J + "/dur.json", "w"))
json.dump(dict(fps=30.0, fps_str="30", width=1080, height=1920, duration=D, frames=N, video="cut.mp4",
  segments=[dict(id="r001", source="raw", src_start=0, src_end=D, out_start=0, out_end=D)]), open(J + "/edit/cut_timeline.json", "w"))
print("ok", N, bounds)
