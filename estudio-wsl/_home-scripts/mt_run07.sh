O=~/Downloads/editonny/2026-11-26-matheus-serie
cp $O/07-dinheiro-parado-perde-valor.mp4 $O/work07/v07_v3_prev.mp4
bash ~/mt_mt_pipe.sh 07 16.95 13.04 0 1 mt_ov07.html $O/work07/v07.mp4 > $O/work07/run6.log 2>&1
bash ~/mt_mt_qa2.sh 07 $O/work07/v07.mp4 07-dinheiro-parado-perde-valor.mp4 07 >> $O/work07/run6.log 2>&1
echo FIN >> $O/work07/run6.log
