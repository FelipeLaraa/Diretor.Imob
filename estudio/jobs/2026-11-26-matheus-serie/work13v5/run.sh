#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work13v5
export PIECE=13v5
PY=~/.local/share/editonny/engine/.venv/bin/python
T0=$(date +%s)
$PY anchors.py < /dev/null | head -1 || exit 1
D=$($PY -c "import json;print(json.load(open('anchors.json'))['D'])")
NF=$($PY -c "import json,math;print(math.ceil(json.load(open('anchors.json'))['D']*30))")
$PY build.py < /dev/null || exit 1
$PY audio5.py < /dev/null || exit 1
echo "audio t=$(( $(date +%s)-T0 ))s D=$D NF=$NF"
rm -rf frames; mkdir -p frames
W=14; PER=$(( (NF + W - 1) / W ))
for i in $(seq 0 $((W-1))); do
  a=$((i*PER)); b=$(( a+PER )); [ $b -gt $NF ] && b=$NF
  node ov/render.js frames $a $b frames < /dev/null > render_$i.log 2>&1 &
done
wait
echo "frames $(ls frames | wc -l) t=$(( $(date +%s)-T0 ))s"
cat render_*.log | head -5
ffmpeg -y -hide_banner -loglevel error -framerate 30 -i frames/f%04d.png -i mix_final.wav -filter_complex "[0:v]format=yuv420p[v]" -map "[v]" -map 1:a -t $D -r 30 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k -ar 48000 -shortest out13.mp4 < /dev/null
echo "encoded t=$(( $(date +%s)-T0 ))s"
ls -la out13.mp4
