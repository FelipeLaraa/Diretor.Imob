SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_ev.py 12 '[("pop",0.2),("tick",2.0),("pop",2.7),("pop",4.2),("fast-whoosh",6.3),("pop",7.2),("tick",8.95),("fast-whoosh",9.4),("pop",10.5),("tick",12.0),("fast-whoosh",12.3),("pop",13.62),("tick",15.3),("pop",15.6),("dull-thud",17.9),("fast-whoosh",18.6),("pop",19.6),("pop",20.2),("fast-whoosh",21.1),("dull-thud",21.2),("notification-ding",21.6),("pop",21.6),("pop",22.05),("pop",22.5),("pop",22.85),("pop",23.15),("pop",23.4)]'
python3 $SP/mt_asmP.py 12
O=~/Downloads/editonny/2026-11-26-matheus-serie
rm -f $O/work12/finp.txt
bash ~/mt_mt_pipe.sh 12 25.2 21.4 0 1 mt_pw12.html $O/work12/v12p.mp4 > $O/work12/runp.log 2>&1
bash ~/mt_mt_qa2.sh 12 $O/work12/v12p.mp4 12-3-coisas-antes-do-ano-virar.mp4 12 >> $O/work12/runp.log 2>&1
echo FIN > $O/work12/finp.txt
