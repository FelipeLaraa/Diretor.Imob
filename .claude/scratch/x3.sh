#!/bin/bash
O="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b6d3f2c9-6980-4cfd-be30-a00fab1002d7/scratchpad"
echo "=== streams ==="
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=nb_read_frames,duration,r_frame_rate -of default=nk=1 /tmp/blurtest.mp4 2>&1
echo "=== extract ==="
for s in 5 27 45 52; do ffmpeg -y -ss "$s" -i /tmp/blurtest.mp4 -frames:v 1 "$O/bl3_$s.jpg" 2>/dev/null; done
ls -la "$O"/bl3_*.jpg
