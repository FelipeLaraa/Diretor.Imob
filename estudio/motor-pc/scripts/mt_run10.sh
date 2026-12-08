O=~/Downloads/editonny/2026-11-26-matheus-serie
bash ~/mt_mt_pipe.sh 10 15.21 11.89 0 1 mt_ov10.html $O/work10/v10.mp4 > $O/work10/run1.log 2>&1
bash ~/mt_mt_qa2.sh 10 $O/work10/v10.mp4 10-o-que-muda-imovel-novo.mp4 10 >> $O/work10/run1.log 2>&1
echo FIN >> $O/work10/run1.log
