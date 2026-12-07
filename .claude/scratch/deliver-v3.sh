#!/bin/bash
V="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders/cards_draft.mp4"
T="/mnt/c/Users/Felipe/AppData/Local/Temp"
OUT="/mnt/c/Users/Felipe/Downloads/Cury-VilaLobos-cards-v3.mp4"
ffmpeg -y -ss 33 -i "$V" -frames:v 1 "$T/v3_33.png" 2>/dev/null
ffmpeg -y -ss 28 -i "$V" -frames:v 1 "$T/v3_28.png" 2>/dev/null
ffmpeg -y -i "$V" -c:v libx264 -crf 28 -preset medium -af "loudnorm=I=-14:TP=-1.0:LRA=11" -c:a aac -b:a 128k -movflags +faststart "$OUT" 2>&1 | tail -1
echo "exit: ${PIPESTATUS[0]}"
ls -la "$OUT" "$T/v3_33.png" "$T/v3_28.png" 2>&1
