cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch || exit 1
tr -d "\r" < face_blur.py > /tmp/face_blur.py
FONT=$(find /usr/share/fonts -iname "DejaVuSans-Bold.ttf" | head -1)
DRAW="drawtext=fontfile=${FONT}:text=imagens ilustrativas:fontcolor=white:fontsize=36:box=1:boxcolor=black@0.5:boxborderw=14:x=(w-text_w)/2:y=h-170:enable=between(t\,20\,32.25)"
SECONDS=0; ~/.face-blur/bin/python /tmp/face_blur.py /tmp/prem_full.mp4 /tmp/Cury-Premium-HQ.mp4 "$DRAW" 2>&1 | tail -1; echo "blur=${SECONDS}s"
ffmpeg -y -ss 18 -t 15 -i /tmp/Cury-Premium-HQ.mp4 -c:v libx264 -crf 24 -c:a aac -movflags +faststart /mnt/c/Users/Felipe/Downloads/Cury-Premium-AMOSTRA.mp4 2>/dev/null
ls -la /mnt/c/Users/Felipe/Downloads/Cury-Premium-AMOSTRA.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
for s in 22 26.5 29.5 31.5; do ffmpeg -y -ss $s -i /tmp/Cury-Premium-HQ.mp4 -frames:v 1 -vf scale=540:-1 $O/b_$s.jpg 2>/dev/null; done
