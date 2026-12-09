for i in $(seq 1 55); do [ -f ~/Downloads/editonny/2026-11-26-matheus-serie/work05/fin7.txt ] && break; sleep 10; done
ls ~/Downloads/editonny/2026-11-26-matheus-serie/work05/fin7.txt
for P in 10 05; do echo == $P; grep -v "^\[" ~/Downloads/editonny/2026-11-26-matheus-serie/work$P/run[27].log | grep -E "nb_frames|MB|I:|Peak:|^0\.[0-9]+$" | tail -8; done
