SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_fix07.py
python3 $SP/mt_ev.py 07 '[("fast-whoosh",0.15),("pop",0.3),("fast-whoosh",3.1),("tick",3.7),("tick",4.4),("dull-thud",5.05),("tick",5.6),("fast-whoosh",6.6),("pop",7.0),("tick",7.8),("tick",9.6),("pop",9.95),("pop",11.6),("fast-whoosh",13.0),("pop",13.2),("pop",13.4),("pop",13.8),("pop",14.2),("pop",14.55),("pop",14.85),("pop",15.1)]'
python3 $SP/mt_asmP.py 07
O=~/Downloads/editonny/2026-11-26-matheus-serie
for i in $(seq 1 400); do [ -f $O/work04/finp.txt ] && break; sleep 10; done
cp $O/07-dinheiro-parado-perde-valor.mp4 $O/work07/v07_room_prev.mp4
bash ~/mt_mt_pipe.sh 07 16.17 13.04 0 1 mt_pw07.html $O/work07/v07p.mp4 > $O/work07/runp.log 2>&1
bash ~/mt_mt_qa2.sh 07 $O/work07/v07p.mp4 07-dinheiro-parado-perde-valor.mp4 07 >> $O/work07/runp.log 2>&1
echo FIN > $O/work07/finp.txt
