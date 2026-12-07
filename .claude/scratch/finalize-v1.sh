#!/bin/bash
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
OUT="/mnt/c/Users/Felipe/Downloads/Cury-VilaLobos-prototipo-v1.mp4"
echo "=== NORMALIZE -14 LUFS ==="
ffmpeg -y -i "$EDIT/cut.mp4" -c:v copy -af "loudnorm=I=-14:TP=-1.0:LRA=11" -c:a aac -b:a 192k -movflags +faststart "$OUT" 2>&1 | tail -4
echo "ffmpeg exit: ${PIPESTATUS[0]}"
echo "=== SAIDA ==="
ls -la "$OUT" 2>&1
ffprobe -v error -show_entries format=duration -show_entries stream=width,height -of default=noprint_wrappers=1 "$OUT" 2>&1
