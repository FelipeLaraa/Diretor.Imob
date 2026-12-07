cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work11v5
PY=~/.local/share/editonny/engine/.venv/bin/python
T0=$(date +%s)
$PY anchors.py < /dev/null | head -1
$PY build.py < /dev/null
$PY audio6.py < /dev/null
rm -rf frames; mkdir -p frames
N=980; W=14; per=$(( (N+W-1)/W ))
for i in $(seq 0 $((W-1))); do a=$((i*per)); b=$(( (i+1)*per )); [ $b -gt $N ] && b=$N
  node ov/render.js frames $a $b frames < /dev/null > render_$i.log 2>&1 &
done
wait
echo "frames: $(ls frames | wc -l)  t=$(( $(date +%s)-T0 ))s"
D=$($PY -c "import json;print(json.load(open('anchors.json'))['D'])")
ffmpeg -y -hide_banner -loglevel error -framerate 30 -i frames/f%04d.png -i mix_final.wav -t $D -r 30 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k -ar 48000 -shortest out11.mp4 < /dev/null
echo "encoded t=$(( $(date +%s)-T0 ))s"
ls -la out11.mp4
