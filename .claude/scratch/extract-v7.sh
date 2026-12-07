#!/bin/bash
V="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders/cards_v7.mp4"
O="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b6d3f2c9-6980-4cfd-be30-a00fab1002d7/scratchpad"
for s in 21.3 22.4 23.5 25.6 27.5 29.0; do
  ffmpeg -y -ss "$s" -i "$V" -frames:v 1 "$O/v7_$s.jpg" 2>/dev/null
done
ls -la "$O"/v7_*.jpg
