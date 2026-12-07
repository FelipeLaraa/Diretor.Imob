B="$HOME/Downloads/editonny/2026-11-06-atmosfera"; cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch
python3 patch2.py
ffmpeg -v error -y -i "/mnt/c/Users/Felipe/Downloads/Avatar Felipe.png" -vf "crop=1330:1520:0:0,colorkey=0xffffff:0.10:0.06,scale=480:-1" $B/project/assets/avatar.png
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
ffmpeg -v error -y -f lavfi -i color=c=0x335577:s=480x549 -i $B/project/assets/avatar.png -filter_complex overlay -frames:v 1 $O/av_check.png
python3 -c "
B='$B';amp=open(B+'/amp.txt').read().strip()
h=open('atm_foto.html',encoding='utf-8').read().replace('\"__AMP__\"','\"'+amp+'\"')
open(B+'/project/compositions/scenes/atm.html','w',encoding='utf-8').write(h)"
cd $B/project; python3 build.py compose 2>&1 | grep -iE "error|ok:"
python3 build.py hf render --quality standard --output renders/v1foto.mp4 2>&1 | grep -iE "^error" | tail -2
OUT=/mnt/c/Users/Felipe/Downloads/Atmosfera-ReageCasa-V1-Foto.mp4
ffmpeg -y -i renders/v1foto.mp4 -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart $OUT 2>/dev/null; ls -la $OUT
for s in 2 14 27 56; do ffmpeg -y -ss $s -i renders/v1foto.mp4 -frames:v 1 -vf scale=300:-1 $O/f_$s.jpg 2>/dev/null; done
ffmpeg -y -i $O/f_2.jpg -i $O/f_14.jpg -i $O/f_27.jpg -i $O/f_56.jpg -filter_complex hstack=4 $O/f_all.jpg 2>/dev/null
