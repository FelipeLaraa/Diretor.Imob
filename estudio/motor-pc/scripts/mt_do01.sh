SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_ev.py 01 '[("fast-whoosh",2.5),("pop",3.3),("tick",4.1),("fast-whoosh",5.08),("pop",5.9),("pop",6.3),("tick",7.1),("fast-whoosh",7.92),("pop",8.7),("tick",9.85),("fast-whoosh",11.1),("fast-whoosh",12.0),("pop",13.2),("dull-thud",14.4),("pop",15.0),("pop",15.15),("pop",15.3),("fast-whoosh",16.2),("pop",16.8),("pop",18.0),("fast-whoosh",18.95),("dull-thud",19.1),("notification-ding",19.5),("pop",19.3),("pop",19.75),("pop",20.2),("pop",20.55),("pop",20.85),("pop",21.1)]'
python3 $SP/mt_asmP.py 01
O=~/Downloads/editonny/2026-11-26-matheus-serie
bash ~/mt_mt_pipe.sh 01 22.5 19.0 0 1 mt_pw01.html $O/work01/v01p.mp4 > $O/work01/runp.log 2>&1
bash ~/mt_mt_qa2.sh 01 $O/work01/v01p.mp4 01-fim-de-semana-custa-uma-entrada.mp4 01 >> $O/work01/runp.log 2>&1
echo FIN > $O/work01/finp.txt
