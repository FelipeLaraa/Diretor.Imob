#!/bin/bash
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project"
V="$P/renders/captioned_draft.mp4"
echo "=== STREAMS ==="
ffprobe -v error -show_entries stream=index,codec_type,codec_name,width,height,channels -of default=noprint_wrappers=1 "$V"
echo "=== FRAMES com legenda ==="
ffmpeg -y -ss 2 -i "$V" -frames:v 1 "/mnt/c/Users/Felipe/AppData/Local/Temp/cap_02.png" 2>/dev/null
ffmpeg -y -ss 16 -i "$V" -frames:v 1 "/mnt/c/Users/Felipe/AppData/Local/Temp/cap_16.png" 2>/dev/null
ffmpeg -y -ss 40 -i "$V" -frames:v 1 "/mnt/c/Users/Felipe/AppData/Local/Temp/cap_40.png" 2>/dev/null
ls -la /mnt/c/Users/Felipe/AppData/Local/Temp/cap_*.png
