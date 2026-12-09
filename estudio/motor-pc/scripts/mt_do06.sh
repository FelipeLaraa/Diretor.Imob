SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_ev.py 06 '[("pop",0.2),("pop",3.0),("tick",4.05),("tick",5.0),("pop",5.95),("fast-whoosh",6.3),("tick",6.65),("tick",7.0),("dull-thud",8.45),("tick",8.6),("fast-whoosh",8.95),("tick",9.5),("tick",10.0),("pop",10.3),("fast-whoosh",11.6),("pop",12.02),("pop",13.4),("tick",13.9),("tick",14.3),("tick",14.7),("tick",15.1),("fast-whoosh",15.3),("dull-thud",15.4),("notification-ding",15.8),("pop",15.74),("pop",16.19),("pop",16.64),("pop",16.99),("pop",17.29),("pop",17.54)]'
python3 $SP/mt_asmP.py 06
O=~/Downloads/editonny/2026-11-26-matheus-serie
rm -f $O/work06/finp.txt
bash ~/mt_mt_pipe.sh 06 18.6 15.34 0 1 mt_pw06.html $O/work06/v06p.mp4 > $O/work06/runp.log 2>&1
bash ~/mt_mt_qa2.sh 06 $O/work06/v06p.mp4 06-mito-juntar-muito.mp4 06 >> $O/work06/runp.log 2>&1
echo FIN > $O/work06/finp.txt
