cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch || exit 1
tr -d "\r" < face_blur.py > /tmp/face_blur.py
P=~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders
ffmpeg -y -ss 18 -t 15 -i $P/premium_v10.mp4 -c:v libx264 -crf 18 -c:a aac /tmp/samp_in.mp4 2>&1 | tail -1
FONT=$(find /usr/share/fonts -iname "DejaVuSans-Bold.ttf" | head -1)
DRAW="drawtext=fontfile=${FONT}:text=imagens ilustrativas:fontcolor=white:fontsize=36:box=1:boxcolor=black@0.5:boxborderw=14:x=(w-text_w)/2:y=h-170:enable=between(t\,2\,14.25)"
~/.face-blur/bin/python /tmp/face_blur.py /tmp/samp_in.mp4 /tmp/samp_hq.mp4 "$DRAW" 2>&1 | tail -2
OUT=/mnt/c/Users/Felipe/Downloads/Cury-Premium-AMOSTRA.mp4
ffmpeg -y -i /tmp/samp_hq.mp4 -c:v libx264 -crf 26 -c:a copy -movflags +faststart $OUT 2>&1 | tail -1
ls -la $OUT
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/4d5c558d-229b-4db7-9884-e70392416ddf/scratchpad
for s in 3 8 10.8 12; do ffmpeg -y -ss $s -i /tmp/samp_hq.mp4 -frames:v 1 -vf scale=540:-1 $O/s_$s.jpg 2>/dev/null; done; ls $O
