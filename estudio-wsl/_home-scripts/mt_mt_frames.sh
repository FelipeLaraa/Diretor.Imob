W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
bash ~/mt_mt_rt.sh 1 >/dev/null 2>&1   # copies html/js/fonts
cd $W/ov
rm -rf $W/frames; mkdir -p $W/frames
node render.js bar 0 0 $W
T=762; K=10; per=$(( (T+K-1)/K ))
for i in $(seq 0 $((K-1))); do
  a=$((i*per)); b=$(( (i+1)*per )); [ $b -gt $T ] && b=$T
  node render.js frames $a $b $W/frames &
done
wait
ls $W/frames | wc -l
