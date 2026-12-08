O=~/Downloads/editonny/2026-11-26-matheus-serie
bash ~/mt_mt_pipe.sh 10 15.21 11.89 0 1 mt_ov10.html $O/work10/v10.mp4 > $O/work10/run2.log 2>&1
bash ~/mt_mt_qa2.sh 10 $O/work10/v10.mp4 10-o-que-muda-imovel-novo.mp4 10 >> $O/work10/run2.log 2>&1
bash ~/mt_mt_pipe.sh 05 26.15 23.06 0 1 mt_ov05.html $O/work05/v05.mp4 > $O/work05/run7.log 2>&1
bash ~/mt_mt_qa2.sh 05 $O/work05/v05.mp4 05-linha-do-tempo-2-anos.mp4 05 >> $O/work05/run7.log 2>&1
echo FIN > $O/work05/fin7.txt
