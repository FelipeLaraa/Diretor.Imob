#!/bin/bash
V="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders/cards_v9.mp4"
echo "arquivo:"; ls -la "$V" 2>&1
echo "render rodando?:"; ps aux | grep -E "hf render|build.py|chromium" | grep -v grep | wc -l
O="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b88e960d-9b75-4146-aba6-d6dc4c13e55e/scratchpad"
if [ -f "$V" ]; then
  for s in 22 36 45; do ffmpeg -y -ss "$s" -i "$V" -frames:v 1 "$O/v9_$s.jpg" 2>/dev/null; done
  ls -la "$O"/v9_*.jpg
fi
