import os, subprocess, sys
P, D, SRC0, SRC1, OUT = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
W = os.path.expanduser("~/Downloads/editonny/2026-11-26-matheus-serie/work" + P)
os.chdir(W)
K = D / (SRC1 - SRC0)
slow = K > 1.0
interp = "framerate=fps=30," if slow else "fps=30,"
fc = (f"[0:v]trim={SRC0}:{SRC1},setpts=(PTS-STARTPTS)*{K:.6f},{interp}scale=1080:1920:flags=lanczos,unsharp=5:5:0.5:5:5:0.0,eq=contrast=1.04:saturation=0.96,setsar=1,format=yuv420p[bg];"
      "[bg][1:v]overlay=0:0[bb];[bb][2:v]overlay=0:0:eof_action=pass,format=yuv420p[v]")
if P in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13"):
    fc = "[0:v]format=yuv420p[v]"
open("fc.txt", "w").write(fc)
if P in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13"):
    inp = ["-framerate", "30", "-i", "frames/f%04d.png", "-i", "mix_final.wav"]; amap = "1:a"
else:
    inp = ["-i", "/mnt/c/Users/Felipe/Downloads/Matheus/bruto/decorado.mp4", "-loop", "1", "-framerate", "30", "-i", "bar.png", "-framerate", "30", "-i", "frames/f%04d.png", "-i", "mix_final.wav"]; amap = "3:a"
cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inp + [
       "-filter_complex_script", "fc.txt", "-map", "[v]", "-map", amap, "-t", str(D), "-r", "30",
       "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", OUT]
r = subprocess.run(cmd, capture_output=True, text=True); print("speed", 1 / K, r.stderr[-800:])
