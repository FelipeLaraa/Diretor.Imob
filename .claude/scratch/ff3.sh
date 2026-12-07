cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch
tr -d "\r" < ff3.py > /tmp/ff3.py; SECONDS=0; python3 /tmp/ff3.py; echo "t=${SECONDS}s"
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
mkdir -p $O; for s in 19 22 26.5 28.8 31; do ffmpeg -y -ss $s -i /tmp/prem_full.mp4 -frames:v 1 -vf scale=540:-1 $O/p_$s.jpg 2>/dev/null; done
