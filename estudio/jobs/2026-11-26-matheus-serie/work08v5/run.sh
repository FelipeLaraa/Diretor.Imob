#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work08v5
export PIECE=08v5
PY=~/.local/share/editonny/engine/.venv/bin/python
D=32.46
NF=974
$PY build.py < /dev/null || exit 1
$PY audio5.py < /dev/null || exit 1
rm -rf frames; mkdir -p frames
W=14; PER=$(( (NF + W - 1) / W ))
for i in $(seq 0 $((W-1))); do
  a=$((i*PER)); b=$(( a+PER )); [ $b -gt $NF ] && b=$NF
  node ov/render.js frames $a $b frames < /dev/null > render_$i.log 2>&1 &
done
wait
echo frames $(ls frames | wc -l)
ffmpeg -y -hide_banner -loglevel error -framerate 30 -i frames/f%04d.png -i mix_final.wav -filter_complex "[0:v]format=yuv420p[v]" -map "[v]" -map 1:a -t $D -r 30 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k -ar 48000 -shortest out08.mp4 < /dev/null
ls -la out08.mp4
