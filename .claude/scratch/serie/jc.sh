J=$HOME/Downloads/editonny/2026-11-09-juros-corretor
tr -d "\r" < jcomp.py > /tmp/jcomp.py; python3 /tmp/jcomp.py
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b23a4e0b-298e-40b0-b004-e5165f2f1e25/scratchpad
for s in 3 15 40 52 58; do ffmpeg -y -ss $s -i $J/edit/cut.mp4 -frames:v 1 -vf scale=240:-1 $O/c_$s.jpg 2>/dev/null; done
ffmpeg -y -i $O/c_3.jpg -i $O/c_15.jpg -i $O/c_40.jpg -i $O/c_52.jpg -i $O/c_58.jpg -filter_complex hstack=5 $O/c_all.jpg 2>/dev/null
