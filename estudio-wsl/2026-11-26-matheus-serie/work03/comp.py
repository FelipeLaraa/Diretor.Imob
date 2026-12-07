import os, subprocess, sys
W = os.path.expanduser("~/Downloads/editonny/2026-11-26-matheus-serie/work03")
os.chdir(W)
D = 25.4; SRC0 = 3.5; SRC1 = 31.7
K = D / (SRC1 - SRC0)          # setpts factor (slow down in time => src plays at 1/K)
SPEED = 1 / K
o = lambda s: (s - SRC0) / SPEED   # src time -> output time
# mirror-man patch keys (src time, cx fraction)
keys = [(19.3, .80), (19.6, .77), (19.9, .72), (20.2, .61), (20.4, .57), (20.6, .54), (20.8, .57), (21.0, .74), (21.2, .94), (21.5, 1.0)]
def pw(vals, scale):
    # piecewise linear expression in t
    expr = f"{vals[-1][1]*scale:.2f}"
    for (t0, a0), (t1, a1) in reversed(list(zip(vals[:-1], vals[1:]))):
        ex = f"({a0*scale:.2f}+({(a1-a0)*scale:.2f})*(t-{t0:.3f})/{(t1-t0):.3f})"
        expr = f"if(lt(t\,{t1:.3f})\,{ex}\,{expr})"
    return expr
ov = [(o(t), c) for t, c in keys]
PW, PH = 420, 560
xexpr = pw([(t, c) for t, c in ov], 1080) + f"-{PW//2}"
xexpr = f"max(0\,min({1080-PW}\,{xexpr}))"
yv = 0.46 * 1920 - PH // 2
t_on, t_off = ov[0][0], ov[-1][0]
fc = (
 f"[0:v]trim={SRC0}:{SRC1},setpts=(PTS-STARTPTS)*{K:.6f},fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5:5:5:0.0,eq=contrast=1.04:saturation=0.96,setsar=1,format=yuv420p[bg];"
 f"[bg]split[b0][b1];[b1]crop={PW}:{PH}:x='{xexpr}':y={yv:.0f},gblur=sigma=26[bl];"
 f"[b0][bl]overlay=x='{xexpr}':y={yv:.0f}:enable='between(t\,{t_on:.3f}\,{t_off:.3f})'[bp];"
 f"[bp][1:v]overlay=0:0[bb];[bb][2:v]overlay=0:0:eof_action=pass,format=yuv420p[v]"
)
open("fc.txt", "w").write(fc)
cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", "/mnt/c/Users/Felipe/Downloads/Matheus/bruto/decorado.mp4",
       "-loop", "1", "-framerate", "30", "-i", "bar.png", "-framerate", "30", "-i", "frames/f%04d.png", "-i", "mix_final.wav",
       "-filter_complex_script", "fc.txt", "-map", "[v]", "-map", "3:a", "-t", str(D), "-r", "30",
       "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", sys.argv[1]]
print(subprocess.run(cmd, capture_output=True, text=True).stderr[-1500:])
