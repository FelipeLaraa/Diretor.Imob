SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_fixcta.py
python3 $SP/mt_asm05.py
python3 $SP/mt_asm13c.py
O=~/Downloads/editonny/2026-11-26-matheus-serie
for i in $(seq 1 500); do [ -f $O/work07/finp.txt ] && break; sleep 10; done
bash ~/mt_mt_tail.sh 05 mt_ov05.html 684 784 26.15 23.06 0 1 05-linha-do-tempo-2-anos.mp4 > $O/tail05b.log 2>&1
bash ~/mt_mt_tail.sh 13 mt_ov13.html 516 628 20.95 17.45 0 1 13-house-flip.mp4 > $O/tail13b.log 2>&1
echo FIN > $O/tails2.txt
