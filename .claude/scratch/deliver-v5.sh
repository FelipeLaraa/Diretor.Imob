#!/bin/bash
V="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders/cards_v5.mp4"
T="/mnt/c/Users/Felipe/AppData/Local/Temp"
OUT="/mnt/c/Users/Felipe/Downloads/Cury-VilaLobos-v5.mp4"
for s in 22 27 33 45 56; do ffmpeg -y -ss $s -i "$V" -frames:v 1 "$T/v5_$s.png" 2>/dev/null; done
ffmpeg -y -i "$V" -c:v libx264 -crf 28 -preset medium -af "loudnorm=I=-14:TP=-1.0:LRA=11" -c:a aac -b:a 128k -movflags +faststart "$OUT" 2>&1 | tail -1
echo "exit: ${PIPESTATUS[0]}"
ls -la "$OUT" "$T"/v5_*.png 2>&1
