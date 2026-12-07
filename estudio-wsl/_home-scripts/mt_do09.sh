SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
O=~/Downloads/editonny/2026-11-26-matheus-serie
while [ ! -f $O/work06/finp.txt ]; do sleep 10; done
python3 $SP/mt_ev.py 09 '[("fast-whoosh",0.15),("dull-thud",0.55),("tick",2.6),("fast-whoosh",3.1),("pop",4.1),("pop",4.75),("fast-whoosh",6.3),("dull-thud",7.0),("pop",8.85),("tick",10.1),("fast-whoosh",11.0),("pop",12.05),("fast-whoosh",13.1),("pop",14.35),("fast-whoosh",14.8),("dull-thud",15.0),("notification-ding",15.4),("pop",15.38),("pop",15.83),("pop",16.28),("pop",16.63),("pop",16.93),("pop",17.18)]'
python3 $SP/mt_asmP.py 09
rm -f $O/work09/finp.txt
bash ~/mt_mt_pipe.sh 09 18.3 14.98 0 1 mt_pw09.html $O/work09/v09p.mp4 > $O/work09/runp.log 2>&1
bash ~/mt_mt_qa2.sh 09 $O/work09/v09p.mp4 09-reforma-em-30-segundos.mp4 09 >> $O/work09/runp.log 2>&1
echo FIN > $O/work09/finp.txt
