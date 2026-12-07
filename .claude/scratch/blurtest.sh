#!/bin/bash
PY="$HOME/.face-blur/bin/python"
SC=/tmp/face_blur.py
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch && tr -d "\r" < face_blur.py > "$SC"
V="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders/cards_v6.mp4"
OUT=/tmp/blurtest.mp4
"$PY" "$SC" "$V" "$OUT" 2>&1 | tail -15
O="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b6d3f2c9-6980-4cfd-be30-a00fab1002d7/scratchpad"
for s in 5 12 27 40 52; do ffmpeg -y -ss "$s" -i "$OUT" -frames:v 1 "$O/blur_$s.jpg" 2>/dev/null; done
ls -la "$O"/blur_*.jpg
