SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_ev.py 02 '[("fast-whoosh",0.25),("pop",0.5),("pop",0.75),("pop",1.0),("pop",1.25),("tick",1.8),("dull-thud",4.4),("fast-whoosh",6.15),("pop",6.3),("pop",6.5),("pop",6.7),("pop",6.9),("pop",7.0),("pop",7.3),("pop",7.6),("fast-whoosh",8.0),("pop",8.4),("tick",9.3),("fast-whoosh",10.0),("pop",10.3),("pop",10.4),("pop",10.8),("pop",11.2),("pop",11.55),("pop",11.85),("pop",12.1)]'
python3 $SP/mt_asmP.py 02
O=~/Downloads/editonny/2026-11-26-matheus-serie
for i in $(seq 1 200); do [ -f $O/work08/finp.txt ] && break; sleep 10; done
cp $O/02-4-roles-ou-1-parcela.mp4 $O/work02/v02_deco_prev.mp4
bash ~/mt_mt_pipe.sh 02 13.12 10.01 0 1 mt_pw02.html $O/work02/v02p.mp4 > $O/work02/runp.log 2>&1
bash ~/mt_mt_qa2.sh 02 $O/work02/v02p.mp4 02-4-roles-ou-1-parcela.mp4 02 >> $O/work02/runp.log 2>&1
echo FIN > $O/work02/finp.txt
