# comparativo lado a lado (bolha x story)
DL=/mnt/c/Users/Felipe/Downloads; F=$HOME/.local/share/editonny/engine/assets/fonts/anton/Anton-Regular.ttf
ffmpeg -y -v error -i $DL/Atmosfera-3-Erros.mp4 -i $DL/Atmosfera-3-Erros-Story.mp4 -filter_complex "[0:v]scale=540:960,pad=540:1040:0:80:color=0x0d1724,drawtext=fontfile=$F:text='BOLHA':fontsize=44:fontcolor=white:borderw=6:bordercolor=black:x=(w-text_w)/2:y=18[l];[1:v]scale=540:960,pad=540:1040:0:80:color=0x0d1724,drawtext=fontfile=$F:text='STORY':fontsize=44:fontcolor=white:borderw=6:bordercolor=black:x=(w-text_w)/2:y=18[r];[l][r]hstack[v]" -map "[v]" -map 0:a -c:v libx264 -crf 23 -preset medium -c:a aac -movflags +faststart $DL/Atmosfera-Comparativo-Bolha-x-Story.mp4
echo done
