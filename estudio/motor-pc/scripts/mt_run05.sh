O=~/Downloads/editonny/2026-11-26-matheus-serie
cp $O/05-linha-do-tempo-2-anos.mp4 $O/work05/v05_v3_prev.mp4
bash ~/mt_mt_pipe.sh 05 26.15 23.06 0 1 mt_ov05.html $O/work05/v05.mp4 > $O/work05/run6.log 2>&1
bash ~/mt_mt_qa2.sh 05 $O/work05/v05.mp4 05-linha-do-tempo-2-anos.mp4 05 >> $O/work05/run6.log 2>&1
echo FIN >> $O/work05/run6.log
