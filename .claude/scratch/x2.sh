#!/bin/bash
O="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b6d3f2c9-6980-4cfd-be30-a00fab1002d7/scratchpad"
for s in 5 27 52; do ffmpeg -y -ss "$s" -i /tmp/blurtest.mp4 -frames:v 1 "$O/bl2_$s.jpg" 2>/dev/null; done
ls -la "$O"/bl2_*.jpg
