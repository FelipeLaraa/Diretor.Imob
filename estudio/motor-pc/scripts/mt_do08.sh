SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_ev.py 08 '[("fast-whoosh",0.25),("pop",0.3),("dull-thud",3.2),("pop",4.2),("tick",6.1),("fast-whoosh",6.4),("pop",7.0),("tick",8.3),("tick",10.5),("fast-whoosh",10.7),("dull-thud",11.0),("dull-thud",11.08),("notification-ding",11.3),("pop",11.95),("fast-whoosh",12.2),("dull-thud",12.8),("pop",14.0),("fast-whoosh",15.3),("pop",15.5),("pop",15.55),("pop",16.0),("pop",16.45),("pop",16.8),("pop",17.1),("pop",17.35)]'
python3 $SP/mt_asmP.py 08
O=~/Downloads/editonny/2026-11-26-matheus-serie
for i in $(seq 1 120); do [ -f $O/work03/finp.txt ] && break; sleep 10; done
cp $O/08-pago-aluguel-cabe-800.mp4 $O/work08/v08_deco_prev.mp4
bash ~/mt_mt_pipe.sh 08 18.44 15.35 0 1 mt_pw08.html $O/work08/v08p.mp4 > $O/work08/runp.log 2>&1
bash ~/mt_mt_qa2.sh 08 $O/work08/v08p.mp4 08-pago-aluguel-cabe-800.mp4 08 >> $O/work08/runp.log 2>&1
echo FIN > $O/work08/finp.txt
