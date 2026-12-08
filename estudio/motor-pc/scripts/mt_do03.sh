SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_ev.py 03 '[("fast-whoosh",0.25),("pop",0.3),("pop",1.3),("pop",1.7),("pop",2.1),("dull-thud",4.4),("tick",7.1),("tick",7.8),("tick",8.5),("fast-whoosh",10.4),("tick",10.55),("tick",10.8),("tick",11.05),("pop",12.3),("tick",13.65),("pop",15.7),("fast-whoosh",16.0),("pop",16.3),("pop",16.5),("pop",16.95),("pop",17.4),("pop",17.75),("pop",18.05),("pop",18.3)]'
python3 $SP/mt_asmP.py 03
O=~/Downloads/editonny/2026-11-26-matheus-serie
cp $O/03-ja-gasto-cabe-800.mp4 $O/work03/v03_deco_prev.mp4
bash ~/mt_mt_pipe.sh 03 19.19 16.12 0 1 mt_pw03.html $O/work03/v03p.mp4 > $O/work03/runp.log 2>&1
bash ~/mt_mt_qa2.sh 03 $O/work03/v03p.mp4 03-ja-gasto-cabe-800.mp4 03 >> $O/work03/runp.log 2>&1
echo FIN > $O/work03/finp.txt
