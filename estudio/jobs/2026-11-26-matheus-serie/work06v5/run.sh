cd ~/Downloads/editonny/2026-11-26-matheus-serie/work06v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY anchors.py >/dev/null; $PY build.py; $PY audio5.py
export PIECE=06v5
NF=$($PY -c "import json;print(int(json.load(open('anchors.json'))['D']*30))")
echo frames $NF
rm -rf frames; mkdir frames
W=12; per=$(( (NF+W-1)/W ))
for i in $(seq 0 $((W-1))); do a=$((i*per)); b=$(( a+per )); [ $b -gt $NF ] && b=$NF
  node ov/render.js frames $a $b frames > render_$i.log 2>&1 &
done
wait
ls frames | wc -l
