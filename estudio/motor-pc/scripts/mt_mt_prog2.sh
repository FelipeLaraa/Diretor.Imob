O=~/Downloads/editonny/2026-11-26-matheus-serie
for f in work02 work04 work07; do ls $O/$f/finp.txt 2>/dev/null; done; ls $O/tails2.txt 2>/dev/null; ps aux | grep -E "mt_do0|mt_dotails|render.js" | grep -v grep | wc -l
