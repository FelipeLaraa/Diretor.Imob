SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
O=~/Downloads/editonny/2026-11-26-matheus-serie
sleep 5
while pgrep -f "[m]t_do12b" > /dev/null || pgrep -f "[m]t_do11.sh" > /dev/null; do sleep 10; done
python3 $SP/mt_asmP.py 09
rm -f $O/work09/finp.txt
bash ~/mt_mt_pipe.sh 09 18.3 14.98 0 1 mt_pw09.html $O/work09/v09p.mp4 > $O/work09/runp.log 2>&1
bash ~/mt_mt_qa2.sh 09 $O/work09/v09p.mp4 09-reforma-em-30-segundos.mp4 09 >> $O/work09/runp.log 2>&1
echo FIN > $O/work09/finp.txt
