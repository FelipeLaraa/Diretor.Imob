#!/bin/bash
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch || exit 1
tr -d "\r" < face_blur.py > /tmp/face_blur.py
V="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders/cards_v6.mp4"
echo "input exists:"; ls -la "$V"
echo "=== run ==="
SECONDS=0
$HOME/.face-blur/bin/python /tmp/face_blur.py "$V" /tmp/blurtest.mp4
echo "=== python rc=$? elapsed=${SECONDS}s ==="
ls -la /tmp/blurtest.mp4
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=nb_read_frames -of default=nk=1 /tmp/blurtest.mp4 2>&1
O="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b6d3f2c9-6980-4cfd-be30-a00fab1002d7/scratchpad"
for s in 5 27 45 52; do ffmpeg -y -ss "$s" -i /tmp/blurtest.mp4 -frames:v 1 "$O/bl3_$s.jpg" 2>/dev/null; done
ls -la "$O"/bl3_*.jpg
echo "=== FIM ==="
