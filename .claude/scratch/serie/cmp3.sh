set -e
E=~/Downloads/editonny/2026-11-10-erros-esfera; O=~/Downloads/editonny/2026-11-10-erros-story-esfera; mkdir -p $O
DL=/mnt/c/Users/Felipe/Downloads; F=$HOME/.local/share/editonny/engine/assets/fonts/anton/Anton-Regular.ttf
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
ffmpeg -y -v error -i $DL/Atmosfera-3-Erros-Story.mp4 -framerate 24 -itsoffset 7.45 -i $E/intro/%04d.png -framerate 24 -itsoffset 33.6 -i $E/mini/%04d.png -framerate 24 -itsoffset 58.3 -i $E/outro/%04d.png \
 -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass[a];[a][2:v]overlay=40:390:eof_action=pass[b];[b][3:v]overlay=0:0:eof_action=repeat[v]" \
 -map "[v]" -map 0:a -c:v libx264 -crf 18 -preset medium -c:a copy -t 59.27 $O/story-esfera.mp4
L="pad=540:1040:0:80:color=0x0d1724,drawtext=fontfile=$F:fontsize=38:fontcolor=white:x=(w-text_w)/2:y=20"
ffmpeg -y -v error -i $DL/Atmosfera-3-Erros.mp4 -i $O/story-esfera.mp4 -filter_complex "[0:v]scale=540:960,$L:text='ATUAL · BOLHA'[l];[1:v]scale=540:960,$L:text='NOVA · STORY + ESFERA'[r];[l][r]hstack[v]" -map "[v]" -map 0:a -c:v libx264 -crf 28 -preset medium -c:a aac -movflags +faststart -t 59.27 $DL/Atmosfera-Comparativo-Bolha-x-Story-Esfera.mp4
for s in 8 20 36 59; do ffmpeg -y -v error -ss $s -i $DL/Atmosfera-Comparativo-Bolha-x-Story-Esfera.mp4 -frames:v 1 -vf scale=360:-2 $SP/c3_$s.jpg; done
ffmpeg -y -v error -i $SP/c3_8.jpg -i $SP/c3_20.jpg -i $SP/c3_36.jpg -i $SP/c3_59.jpg -filter_complex "[0][1][2][3]hstack=4" $SP/c3.jpg
echo ok
