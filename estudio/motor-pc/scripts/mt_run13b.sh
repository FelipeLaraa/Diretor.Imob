O=~/Downloads/editonny/2026-11-26-matheus-serie
bash ~/mt_mt_pipe.sh 13 26.2 23.54 0 1 mt_ov13.html $O/work13/v13.mp4 comp > $O/work13/run13b.log 2>&1
bash ~/mt_mt_qa2.sh 13 $O/work13/v13.mp4 13-house-flip.mp4 13 >> $O/work13/run13b.log 2>&1
bash ~/mt_mt_cr13.sh
echo FIN >> $O/work13/run13b.log
