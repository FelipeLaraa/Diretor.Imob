S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
cp "$S/fonts/BarlowCondensed-ExtraBold.ttf" /tmp/bc.ttf
DL=/mnt/c/Users/Felipe/Downloads; IN=$DL/Atmosfera-Previa-Final.mp4; OUT=$DL/Atmosfera-Previa-Pro-Corretor.mp4
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
tag(){ echo "drawtext=fontfile=/tmp/bc.ttf:text='$1':fontsize=74:fontcolor=0x0d1724:box=1:boxcolor=0xffc23a:boxborderw=20:x=(w-text_w)/2:y=1590:enable='between(t,$2,$3)'"; }
SUB="drawtext=fontfile=/tmp/bc.ttf:text='VOCÊ SÓ FALA. A ANIMAÇÃO É COM A GENTE.':fontsize=46:fontcolor=white:borderw=4:bordercolor=0x0d1724:x=(w-text_w)/2:y=1712"
VF="$(tag 'VOCÊ GRAVA NA SALA' 0 7.2),$(tag 'VOCÊ GRAVA NA MESA' 7.2 34.15),$(tag 'VOCÊ GRAVA NA VARANDA' 34.15 70),$SUB"
ffmpeg -y -v error -i $IN -vf "$VF" -c:v libx264 -crf 27 -preset medium -c:a copy -movflags +faststart $OUT
ls -la $OUT
for s in 3 20 50; do ffmpeg -y -v error -ss $s -i $OUT -frames:v 1 -vf scale=300:-2 $SP/t$s.jpg; done
ffmpeg -y -v error -i $OUT -vf "select='eq(n,90)+eq(n,600)+eq(n,1500)',scale=300:-2,tile=3x1" -vsync 0 -frames:v 1 $SP/tag.jpg
