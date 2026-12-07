pkill -f "[m]t_vall2" ; pkill -f "[m]t_mt_vgen" ; pkill -f "[e]dge-tts"
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
python3 $SP/mt_fix44b.py && python3 $SP/mt_edit44.py && cp $SP/mt_vgen.sh ~/mt_mt_vgen.sh && sed -i 's/\r$//' ~/mt_mt_vgen.sh
grep -c "Comenta CABE" ~/mt_mt_vgen.sh
rm -rf ~/Downloads/editonny/2026-11-26-matheus-serie/work
bash ~/mt_vall2.sh
