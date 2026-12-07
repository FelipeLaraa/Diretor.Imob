O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/0d3ff0cc-8c2b-4bd3-8171-3d586376927b/scratchpad
V=/mnt/c/Users/Felipe/Downloads/Perdizes-Corretor-IA.mp4
i=0; for t in 5.0 6.5 10.2 11.0 12.2 19.5 24.9 25.2 25.8 26.2 38.5 40.8; do i=$((i+1)); ffmpeg -y -v error -ss $t -i $V -frames:v 1 -vf scale=360:-1 /tmp/h$(printf %02d $i).png; done
ffmpeg -y -v error -i /tmp/h%02d.png -vf tile=6x2 -frames:v 1 $O/g3b.jpg
python3 -c "
import json;W=json.load(open('/home/felipe/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor/edit/words.json'));print(' '.join(f\"{w['w']}@{w['s']:.2f}\" for w in W if 20<w['s']<28 or w['s']<11 and w['s']>3))"
