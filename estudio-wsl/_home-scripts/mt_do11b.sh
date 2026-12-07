SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
O=~/Downloads/editonny/2026-11-26-matheus-serie
sleep 5
while pgrep -f "[m]t_do09b" > /dev/null; do sleep 10; done
python3 $SP/mt_asmP.py 11
rm -f $O/work11/finp.txt
bash ~/mt_mt_pipe.sh 11 20.5 17.2 0 1 mt_pw11.html $O/work11/v11p.mp4 > $O/work11/runp.log 2>&1
bash ~/mt_mt_qa2.sh 11 $O/work11/v11p.mp4 11-mito-reforma-nao-me-afeta.mp4 11 >> $O/work11/runp.log 2>&1
echo FIN > $O/work11/finp.txt
