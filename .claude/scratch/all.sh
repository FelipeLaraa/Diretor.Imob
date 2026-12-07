cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch || exit 1
tr -d "\r" < ff3.py > /tmp/ff3.py; python3 /tmp/ff3.py | head -c 50; echo
tr -d "\r" < face_blur.py > /tmp/face_blur.py
FONT=$(find /usr/share/fonts -iname "DejaVuSans-Bold.ttf" | head -1)
DRAW="drawtext=fontfile=${FONT}:text=imagens ilustrativas:fontcolor=white:fontsize=36:box=1:boxcolor=black@0.5:boxborderw=14:x=(w-text_w)/2:y=h-170:enable=between(t\,20\,32.25)"
HQ=~/Downloads/editonny/Cury-Premium-HQ.mp4
~/.face-blur/bin/python /tmp/face_blur.py /tmp/prem_full.mp4 $HQ "$DRAW" 2>&1 | tail -1
D=/mnt/c/Users/Felipe/Downloads
ffmpeg -y -i $HQ -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart $D/Cury-VilaLobos-PREMIUM.mp4 2>/dev/null
cp $HQ $D/Cury-VilaLobos-PREMIUM-HQ.mp4
ffmpeg -i $HQ -af loudnorm=print_format=summary -f null - 2>&1 | grep "Input Integrated"
ffprobe -v error -show_entries format=duration -of csv=p=0 $HQ
ls -la $D/Cury-VilaLobos-PREMIUM*.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
for s in 5 27.6 45 56; do ffmpeg -y -ss $s -i $HQ -frames:v 1 -vf scale=360:-1 $O/f_$s.jpg 2>/dev/null; done
