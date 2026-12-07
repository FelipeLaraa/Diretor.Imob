O=~/Downloads/editonny/2026-11-26-matheus-serie
ps aux | grep -E "mt_do0|render.js|mt_mt_pipe" | grep -v grep | wc -l
ls -la --time-style=+%H:%M $O/*.mp4 | awk '{print $6, $7}' | sed 's#.*/##'
for P in 03 08; do grep -E "nb_frames|MB|I:|Peak" $O/work$P/runp.log | tail -4; done
ls $O/work02/frames 2>/dev/null | wc -l
