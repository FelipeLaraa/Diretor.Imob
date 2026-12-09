O=~/Downloads/editonny/2026-11-26-matheus-serie
for P in 01 06 09 11 12; do mkdir -p $O/work$P; bash ~/mt_mt_vgen.sh $P > ~/mt_v$P.log 2>&1; echo done $P; done > $O/voices2.log
echo ALLV >> $O/voices2.log
