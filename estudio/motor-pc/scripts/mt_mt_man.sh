W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
cd $W; rm -rf man; mkdir man
SRC=/mnt/c/Users/Felipe/Downloads/Matheus/bruto/decorado.mp4
ffmpeg -y -loglevel error -ss 19.0 -t 2.8 -i $SRC -vf "fps=5,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=22:x=4:y=4,scale=288:512,tile=7x2" -frames:v 1 man/m1.jpg
ffmpeg -y -loglevel error -ss 31.0 -t 2.8 -i $SRC -vf "fps=5,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=22:x=4:y=4,scale=288:512,tile=7x2" -frames:v 1 man/m2.jpg
cp man/m1.jpg /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/man1.jpg
cp man/m2.jpg /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/man2.jpg
