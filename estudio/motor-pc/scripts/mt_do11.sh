SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
O=~/Downloads/editonny/2026-11-26-matheus-serie
while [ ! -f $O/work09/finp.txt ]; do sleep 10; done
python3 $SP/mt_ev.py 11 '[("pop",0.2),("dull-thud",2.64),("tick",3.0),("tick",3.3),("pop",3.5),("fast-whoosh",4.1),("pop",4.9),("pop",5.55),("dull-thud",5.9),("tick",6.2),("pop",7.0),("dull-thud",7.8),("tick",8.0),("pop",8.7),("pop",9.5),("tick",10.7),("fast-whoosh",11.6),("dull-thud",13.0),("tick",13.2),("tick",13.4),("dull-thud",14.9),("fast-whoosh",16.9),("notification-ding",17.6),("pop",17.58),("pop",18.03),("pop",18.48),("pop",18.83),("pop",19.13),("pop",19.38)]'
python3 $SP/mt_asmP.py 11
rm -f $O/work11/finp.txt
bash ~/mt_mt_pipe.sh 11 20.5 17.2 0 1 mt_pw11.html $O/work11/v11p.mp4 > $O/work11/runp.log 2>&1
bash ~/mt_mt_qa2.sh 11 $O/work11/v11p.mp4 11-mito-reforma-nao-me-afeta.mp4 11 >> $O/work11/runp.log 2>&1
echo FIN > $O/work11/finp.txt
