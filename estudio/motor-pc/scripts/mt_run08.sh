O=~/Downloads/editonny/2026-11-26-matheus-serie
bash ~/mt_mt_pipe.sh 08 18.63 15.53 3.5 17.47 mt_ov08.html $O/work08/v08.mp4 > $O/work08/run1.log 2>&1
bash ~/mt_mt_qa2.sh 08 $O/work08/v08.mp4 08-pago-aluguel-cabe-800.mp4 08 >> $O/work08/run1.log 2>&1
echo FIN >> $O/work08/run1.log
