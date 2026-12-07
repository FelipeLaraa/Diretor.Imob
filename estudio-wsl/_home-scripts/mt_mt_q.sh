O=~/Downloads/editonny/2026-11-26-matheus-serie
for P in 10 13 07; do echo == $P; grep -v "^\[" $O/work$P/run*.log 2>/dev/null | grep -E "I:|Peak:|LRA:|nb_frames|MB|^0\.[0-9]+$" | tail -9; done
