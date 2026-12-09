O=~/Downloads/editonny/2026-11-26-matheus-serie
ls -la --time-style=+%H:%M $O/*.mp4 | awk '{print $5/1048576 " MB", $6, $7}' | sed 's#/home/felipe/Downloads/editonny/2026-11-26-matheus-serie/##'
ls $O/contact
for P in 05 07 08 10 13; do echo == $P; tail -1 $O/work$P/run*.log 2>/dev/null | tail -2 | cut -c1-100; done
ps aux | grep -E "render.js|mt_run10|mt_mt_pipe" | grep -v grep | wc -l
