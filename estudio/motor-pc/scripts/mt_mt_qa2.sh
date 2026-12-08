# usage: mt_qa2.sh P SRCFILE FINALNAME CONTACTNAME
P=$1; SRC=$2; NAME=$3; CN=$4
O=~/Downloads/editonny/2026-11-26-matheus-serie; W=$O/work$P
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
cp $SRC $O/$NAME; F=$O/$NAME
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,duration,nb_frames -of compact $F
ls -la $F | awk '{print $5/1048576 " MB"}'
ffmpeg -hide_banner -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:|LRA:)"
echo SIL; ffmpeg -hide_banner -i $W/voice.wav -af silencedetect=n=-40dB:d=0.15 -f null - 2>&1 | grep silence_duration | sed 's/.*duration: \([0-9.]*\).*/\1/' | sort -r | head -2
echo SCENE; ffmpeg -hide_banner -i $F -vf "select='gte(scene,0)',metadata=print:file=-" -an -f null - 2>/dev/null | grep scene_score | sed 's/.*=//' | sort -r | head -3
ffmpeg -y -loglevel error -i $F -vn -ac 1 -ar 16000 $W/final_a.wav
cd $W; cp ../work03/whf.py . 2>/dev/null; ~/.local/share/editonny/engine/.venv/bin/python whf.py
ffmpeg -y -loglevel error -i $F -vf "fps=2,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=26:x=6:y=6:box=1:boxcolor=black@0.5,scale=240:427,tile=9x6" -frames:v 1 -q:v 3 $O/contact/$CN.jpg
ffmpeg -y -loglevel error -i $O/contact/$CN.jpg -vf "crop=2160:1281:0:0" $SP/shA.jpg
ffmpeg -y -loglevel error -i $O/contact/$CN.jpg -vf "crop=2160:1281:0:1281" $SP/shB.jpg
