O=~/Downloads/editonny/2026-11-26-matheus-serie
for P in 02 03 04 05 07 08 13; do
 F=$(ls $O/*.mp4 | grep "/$P-")
 echo "== $P $(basename $F) dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F) size=$(du -m $F | cut -f1)MB fps=$(ffprobe -v error -select_streams v -show_entries stream=avg_frame_rate -of csv=p=0 $F)"
 ffmpeg -hide_banner -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr '\n' ' '; echo
 echo "silmax $(ffmpeg -hide_banner -i $O/work$P/voice.wav -af silencedetect=n=-40dB:d=0.15 -f null - 2>&1 | grep silence_duration | sed 's/.*duration: \([0-9.]*\).*/\1/' | sort -r | head -1)"
 echo "scene $(ffmpeg -hide_banner -i $F -vf "select='gte(scene,0)',metadata=print:file=-" -an -f null - 2>/dev/null | grep scene_score | sed 's/.*=//' | sort -r | head -1)"
done
