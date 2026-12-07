#!/bin/bash
IN="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project/renders/captioned_draft.mp4"
OUT="/mnt/c/Users/Felipe/Downloads/Cury-VilaLobos-legendado-v2.mp4"
ffmpeg -y -i "$IN" -c:v libx264 -crf 28 -preset medium -af "loudnorm=I=-14:TP=-1.0:LRA=11" -c:a aac -b:a 128k -movflags +faststart "$OUT" 2>&1 | tail -2
echo "exit: ${PIPESTATUS[0]}"
ls -la "$OUT" 2>&1
