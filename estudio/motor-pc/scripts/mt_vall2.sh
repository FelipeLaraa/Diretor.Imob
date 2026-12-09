O=~/Downloads/editonny/2026-11-26-matheus-serie
for P in 03 08 02 04 07; do cp $O/work$P/voice.wav $O/work$P/voice_old.wav 2>/dev/null; bash ~/mt_mt_vgen.sh $P > ~/mt_v$P.log 2>&1; echo done $P; done > $O/voices.log
echo ALLV >> $O/voices.log
