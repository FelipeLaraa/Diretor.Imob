cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch && tr -d "\r" < sphere.py > /tmp/sphere.py
SECONDS=0; ~/.face-blur/bin/python -I /tmp/sphere.py; echo "t=$SECONDS"
O=~/Downloads/editonny/2026-11-10-erros-esfera; B=~/Downloads/editonny/2026-11-09-erros/project/renders/erros.mp4
ffmpeg -y -i $B -framerate 24 -itsoffset 7.45 -i $O/intro/%04d.png -framerate 24 -itsoffset 33.6 -i $O/mini/%04d.png -framerate 24 -itsoffset 58.3 -i $O/outro/%04d.png \
 -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass[a];[a][2:v]overlay=40:390:eof_action=pass[b];[b][3:v]overlay=0:0:eof_action=repeat[v]" \
 -map "[v]" -map 0:a -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart -t 59.27 $O/Atmosfera-Esfera-v1.mp4 2>&1 | tail -1
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad
ffmpeg -y -ss 7.3 -t 1.4 -i $O/Atmosfera-Esfera-v1.mp4 -vf "fps=6,scale=180:-1,tile=9x1" -frames:v 1 $SP/intro_strip.jpg 2>/dev/null
for s in 36 58.2 58.6 59.1; do ffmpeg -y -ss $s -i $O/Atmosfera-Esfera-v1.mp4 -frames:v 1 -vf scale=360:-1 $SP/x_$s.jpg 2>/dev/null; done
ls -la $O/*.mp4
