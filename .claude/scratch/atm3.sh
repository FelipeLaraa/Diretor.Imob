B="$HOME/Downloads/editonny/2026-11-06-atmosfera"; cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch
python3 -c "
B='$B';amp=open(B+'/amp.txt').read().strip()
h=open('atm.html',encoding='utf-8').read().replace('\r','').replace('\"__AMP__\"','\"'+amp+'\"')
open(B+'/project/compositions/scenes/atm.html','w',encoding='utf-8').write(h)"
cd $B/project; python3 build.py compose 2>&1 | grep -iE "error|ok:"
python3 build.py hf render --quality standard --output renders/v1b.mp4 2>&1 | grep -iE "^error" | tail -2
OUT=/mnt/c/Users/Felipe/Downloads/Atmosfera-ReageCasa-V1.mp4
ffmpeg -y -i renders/v1b.mp4 -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart $OUT 2>/dev/null; ls -la $OUT
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
for s in 9 12 33 36; do ffmpeg -y -ss $s -i renders/v1b.mp4 -frames:v 1 -vf scale=300:-1 $O/b_$s.jpg 2>/dev/null; done
ffmpeg -y -i $O/b_9.jpg -i $O/b_12.jpg -i $O/b_33.jpg -i $O/b_36.jpg -filter_complex hstack=4 $O/b_all.jpg 2>/dev/null
