W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
O=~/Downloads/editonny/2026-11-26-matheus-serie
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
cat $W/mixlog.json
ffmpeg -y -loglevel error -i $1 -vf "fps=2,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=26:x=6:y=6:box=1:boxcolor=black@0.5,scale=240:427,tile=9x6" -frames:v 1 -q:v 3 $O/contact/03.jpg
ffmpeg -y -loglevel error -i $O/contact/03.jpg -vf "crop=2160:1281:0:0" $SP/sheetA.jpg
ffmpeg -y -loglevel error -i $O/contact/03.jpg -vf "crop=2160:1281:0:1281" $SP/sheetB.jpg
ffmpeg -hide_banner -i $1 -af ebur128=peak=true -f null - 2>&1 | tail -12
