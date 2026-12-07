cd /mnt/c/Users/Felipe/Downloads; W=$HOME/.local/share/editonny/engine/assets/sfx/woven/fast-whoosh.wav
B=Floyd-R2-BlackFriday.mp4; T=Floyd-R2-Tour.mp4
ffmpeg -v error -y -i $B -i $T -i $W -filter_complex "\
[0:v]trim=0:8.45,setpts=PTS-STARTPTS[v1];[0:a]atrim=0:8.45,asetpts=PTS-STARTPTS,afade=t=out:st=8.39:d=0.06[a1];\
[0:v]trim=14.30:16.40,setpts=PTS-STARTPTS[v2];[0:a]atrim=14.30:16.40,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=2.04:d=0.06[a2];\
[1:v]trim=0,setpts=PTS-STARTPTS[v3];[1:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.04[a3];\
[v1][a1][v2][a2][v3][a3]concat=n=3:v=1:a=1[v][a0];\
[2:a]asplit=2[w1][w2];[w1]volume=0.35,adelay=8300|8300[x1];[w2]volume=0.35,adelay=10400|10400[x2];\
[a0][x1][x2]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1:LRA=11[a]" \
-map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 160k -movflags +faststart Floyd-R2-Completo.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 Floyd-R2-Completo.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/5158c620-bddb-43a4-b93c-467425d21f1f/scratchpad
ffmpeg -v error -y -ss 7.5 -t 4 -i Floyd-R2-Completo.mp4 -vf "fps=3,scale=180:-1,tile=6x2" -frames:v 1 $O/cmp.jpg
