# usage: mt_tail.sh P HTML START T D CTA S0 S1 FINAL
P=$1; HTML=$2; START=$3; T=$4; D=$5; CTA=$6; S0=$7; S1=$8; FINAL=$9
O=~/Downloads/editonny/2026-11-26-matheus-serie; W=$O/work$P
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
mkdir -p $W/ov; cp $SP/$HTML $W/ov/ov.html
export PIECE=$P
cd $W/ov
K=10; n=$((T-START)); per=$(( (n+K-1)/K ))
for i in $(seq 0 $((K-1))); do a=$((START+i*per)); b=$((a+per)); [ $b -gt $T ] && b=$T; [ $a -lt $T ] && node render.js frames $a $b $W/frames & done
wait
bash ~/mt_mt_pipe.sh $P $D $CTA $S0 $S1 $HTML $W/vtail.mp4 comp
bash ~/mt_mt_qa2.sh $P $W/vtail.mp4 $FINAL $P
echo TAILDONE $P
