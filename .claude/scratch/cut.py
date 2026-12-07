import subprocess,os
V="/mnt/c/Users/Felipe/Downloads/WhatsApp Video 2026-11-05 at 15.32.43.mp4"
J=os.path.expanduser("~/Downloads/editonny/2026-11-05-teste-rapido/edit")
S=[(0.0,1.35),(6.0,7.35),(8.75,9.95),(11.75,12.65),(13.05,14.75),(16.05,19.45),(20.05,24.95),(25.65,27.05),(29.75,34.75),(35.45,37.75)]
f=[]
for i,(a,b) in enumerate(S):
    f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop=572:464:0:0,scale=1080:876:flags=lanczos,setsar=1[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03:.3f}:d=0.03[a{i}]")
f.append("".join(f"[v{i}][a{i}]" for i in range(len(S)))+f"concat=n={len(S)}:v=1:a=1[cv][ca]")
f.append("color=c=0x0d1724:s=1080x1920:r=30[bg];[bg][cv]overlay=0:680:shortest=1,format=yuv420p[v];[ca]loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]")
r=subprocess.run(["ffmpeg","-y","-i",V,"-filter_complex",";".join(f),"-map","[v]","-map","[a]","-r","30","-c:v","libx264","-crf","16","-preset","fast","-c:a","aac","-b:a","192k",J+"/cut.mp4"],capture_output=True,text=True)
print(r.returncode,r.stderr[-300:])
