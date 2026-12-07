import subprocess, os, sys, math, array
V = "/mnt/c/Users/Felipe/Downloads/Video Decorado Atmosfera Jaguaré.mp4"
R = os.path.expanduser("~/Downloads/editonny/2026-11-06-serie")
CUTS = {
 1: (55.0, [(3.0,3.3,0),(14.0,4.4,0),(21.0,7.5,1),(38.0,6.0,1),(48.0,6.1,1),(6.0,3.0,0),(8.0,3.0,0),(28.0,2.0,0),(41.0,8.0,1),(21.0,4.6,1),(53.5,3.8,0)]),
 2: (54.0, [(3.0,3.3,0),(14.0,3.2,0),(18.6,2.45,0),(15.5,4.5,0),(3.5,3.65,0),(28.0,5.5,0),(33.0,1.2,0),(41.5,3.43,0),(7.0,6.5,0),(10.0,2.67,0),(21.0,6.0,1),(38.0,5.8,1),(53.5,3.8,0)]),
 3: (56.0, [(3.0,3.3,0),(14.0,1.46,0),(17.0,3.5,0),(18.6,3.5,0),(21.0,3.75,0),(38.0,3.5,0),(48.0,4.5,0),(34.8,2.8,0),(53.5,1.5,0),(21.0,6.0,1),(38.0,4.5,1),(7.5,3.5,0),(28.0,3.4,0),(41.0,5.0,1),(53.5,3.8,0)]),
 4: (56.0, [(3.0,3.3,0),(14.0,3.2,0),(18.6,2.77,0),(21.0,7.5,1),(38.0,6.0,1),(48.0,4.13,1),(6.0,3.5,0),(8.5,3.3,0),(28.0,3.5,0),(41.5,5.67,0),(21.0,6.29,1),(53.5,3.8,0)]),
}
for n, (D, S) in CUTS.items():
    J = f"{R}/v{n}"; E = J + "/edit"; os.makedirs(E, exist_ok=True)
    f = []
    for i, (a, d, bl) in enumerate(S):
        x = f"[0:v]trim={a}:{a+d},setpts=PTS-STARTPTS,delogo=x=128:y=383:w=226:h=80,scale=1088:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=30"
        if bl: x += ",gblur=sigma=28,eq=brightness=-0.18:saturation=0.8"
        f.append(x + f"[v{i}]")
    f.append("".join(f"[v{i}]" for i in range(len(S))) + f"concat=n={len(S)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=6,trim=0:{D},format=yuv420p[v]")
    f.append(f"[1:a]apad,atrim=0:{D},loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]")
    r = subprocess.run(["ffmpeg", "-y", "-i", V, "-i", J + "/voz.mp3", "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-c:a", "aac", "-b:a", "192k", E + "/cut.mp4"], capture_output=True, text=True)
    print(n, "cut", r.returncode, r.stderr[-200:] if r.returncode else "", "sum", round(sum(d for _, d, _ in S), 2))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", J + "/voz.mp3", "-ac", "1", "-ar", "3000", "-f", "s16le", "-"], capture_output=True).stdout
    a = array.array("h", raw); k = 100
    rms = [math.sqrt(sum(v * v for v in a[i:i + k]) / k) for i in range(0, len(a), k)]; m = max(rms)
    open(J + "/amp.txt", "w").write("".join(str(min(9, int(10 * x / m * 1.6))) for x in rms))
    open(J + "/dur.txt", "w").write(str(D))
