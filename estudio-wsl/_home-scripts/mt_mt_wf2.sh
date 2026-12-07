O=~/Downloads/editonny/2026-11-26-matheus-serie
for i in $(seq 1 55); do [ -f $O/work13/fin15.txt ] && break; sleep 10; done
grep -E "TAILDONE|ALLFIN" $O/tails.log; ls $O/work13/fin15.txt
