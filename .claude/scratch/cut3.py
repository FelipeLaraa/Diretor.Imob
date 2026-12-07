import subprocess,os
V="/mnt/c/Users/Felipe/Downloads/Video Decorado Atmosfera Jaguaré.mp4"
J=os.path.expanduser("~/Downloads/editonny/2026-11-06-atmosfera")
E=J+"/edit"; os.makedirs(E,exist_ok=True)
# (src_a, src_b, blur)  -> concatenated back to back, total 60.0s
S=[(3.0,6.3,0),(14.0,17.2,0),(15.0,18.6,0),(18.6,22.2,0),
   (6.0,9.8,0),(9.5,12.8,0),(28.0,31.0,0),(42.0,45.0,0),(45.0,47.7,0),
   (21.0,28.7,1),(48.0,56.3,1),
   (21.0,24.5,0),(38.5,41.7,0),(34.8,37.6,0),(53.5,57.3,0)]
f=[]
for i,(a,b,bl) in enumerate(S):
    x=f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,delogo=x=128:y=383:w=226:h=80,scale=1088:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=30"
    if bl: x+=",gblur=sigma=28,eq=brightness=-0.18:saturation=0.8"
    f.append(x+f"[v{i}]")
f.append("".join(f"[v{i}]" for i in range(len(S)))+f"concat=n={len(S)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=2,trim=0:60,format=yuv420p[v]")
f.append("[1:a]apad,atrim=0:60,loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]")
r=subprocess.run(["ffmpeg","-y","-i",V,"-i",J+"/voz.mp3","-filter_complex",";".join(f),"-map","[v]","-map","[a]","-r","30","-c:v","libx264","-crf","16","-preset","fast","-g","30","-keyint_min","30","-c:a","aac","-b:a","192k",E+"/cut.mp4"],capture_output=True,text=True)
print(r.returncode,r.stderr[-400:])
