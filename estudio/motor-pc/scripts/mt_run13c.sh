O=~/Downloads/editonny/2026-11-26-matheus-serie
cp $O/13-house-flip.mp4 $O/work13/v13_v1_prev.mp4
bash ~/mt_mt_pipe.sh 13 22.43 19.78 0 1 mt_ov13.html $O/work13/v13.mp4 > $O/work13/run14.log 2>&1
bash ~/mt_mt_qa2.sh 13 $O/work13/v13.mp4 13-house-flip.mp4 13 >> $O/work13/run14.log 2>&1
echo FIN >> $O/work13/run14.log
