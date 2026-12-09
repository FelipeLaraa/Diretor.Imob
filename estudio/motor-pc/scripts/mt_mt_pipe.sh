# usage: mt_pipe.sh P D CTA_T SRC0 SRC1 HTML OUT [stage list: frames audio comp]
P=$1; D=$2; CTA=$3; S0=$4; S1=$5; HTML=$6; OUT=$7; shift 7; STAGES="${@:-frames audio comp}"
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
O=~/Downloads/editonny/2026-11-26-matheus-serie; W=$O/work$P
PY=~/.local/share/editonny/engine/.venv/bin/python
mkdir -p $W/ov
cp $SP/$HTML $W/ov/ov.html; cp $SP/mt_render.js $W/ov/render.js
cp ~/Downloads/editonny/marcas/matheus/fontes/BarlowCondensed-Bold.ttf $W/ov/
cp ~/Downloads/editonny/marcas/matheus/fontes/Oswald\[wght\].ttf $W/ov/Oswald.ttf
cp $SP/mt_paper.js $W/ov/paper.js; (cd $W/ov && node paper.js $W/ov/paper.png)
export PIECE=$P
for st in $STAGES; do
 case $st in
 frames)
  cd $W/ov; rm -rf $W/frames; mkdir -p $W/frames
  node render.js bar 0 0 $W 2>/dev/null || true
  T=$(python3 -c "print(round($D*30))"); K=10; per=$(( (T+K-1)/K ))
  for i in $(seq 0 $((K-1))); do a=$((i*per)); b=$(( (i+1)*per )); [ $b -gt $T ] && b=$T; [ $a -lt $T ] && node render.js frames $a $b $W/frames & done
  wait; ls $W/frames | wc -l;;
 audio) cp $SP/mt_audio2.py $W/audio2.py; $PY $W/audio2.py $P $D $CTA;;
 comp) cp $SP/mt_comp2.py $W/comp2.py; python3 -W ignore $W/comp2.py $P $D $S0 $S1 $OUT; ls -la $OUT;;
 esac
done
