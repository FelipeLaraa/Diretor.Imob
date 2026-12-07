#!/bin/bash
V="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders/cards_draft.mp4"
T="/mnt/c/Users/Felipe/AppData/Local/Temp"
for s in 12 22 28 33 39 56; do
  ffmpeg -y -ss $s -i "$V" -frames:v 1 "$T/v3_$s.png" 2>/dev/null
done
ls -la "$T"/v3_*.png
