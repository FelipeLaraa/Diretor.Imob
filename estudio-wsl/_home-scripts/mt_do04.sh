SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_fix04.py
EV=$(python3 -c "
ev=[('fast-whoosh',0.25),('pop',0.3),('pop',2.9)]
for i in range(20):
    ev.append(('dull-thud' if i%5==4 else 'tick', round(0.3+i*0.34+0.45,2)))
ev+= [('tick',3.6),('tick',5.2),('pop',7.9),('fast-whoosh',9.05),('pop',10.5),('fast-whoosh',11.6),('pop',12.0),('tick',12.3),('fast-whoosh',13.5),('pop',13.65),('pop',13.8),('pop',14.25),('pop',14.7),('pop',15.05),('pop',15.35),('pop',15.6)]
print(repr(ev))")
python3 $SP/mt_ev.py 04 "$EV"
python3 $SP/mt_asmP.py 04
O=~/Downloads/editonny/2026-11-26-matheus-serie
for i in $(seq 1 300); do [ -f $O/work02/finp.txt ] && break; sleep 10; done
cp $O/04-conta-delivery-ano.mp4 $O/work04/v04_deco_prev.mp4
bash ~/mt_mt_pipe.sh 04 16.7 13.51 0 1 mt_pw04.html $O/work04/v04p.mp4 > $O/work04/runp.log 2>&1
bash ~/mt_mt_qa2.sh 04 $O/work04/v04p.mp4 04-conta-delivery-ano.mp4 04 >> $O/work04/runp.log 2>&1
echo FIN > $O/work04/finp.txt
