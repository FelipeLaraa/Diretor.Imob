#!/bin/bash
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch || exit 1
tr -d "\r" < face_blur.py > /tmp/face_blur.py
PY="$HOME/.face-blur/bin/python"
V="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/renders/cards_v8.mp4"
FONT=$(find /usr/share/fonts -iname "DejaVuSans-Bold.ttf" 2>/dev/null | head -1)
echo "font: $FONT"
HQ=/tmp/Cury-FINAL.mp4
DRAW="drawtext=fontfile=${FONT}:text=imagens ilustrativas:fontcolor=white:fontsize=36:box=1:boxcolor=black@0.5:boxborderw=14:x=(w-text_w)/2:y=h-170:enable=between(t\,20.9\,26.3)"
echo "=== blur + disclaimer ==="
SECONDS=0
"$PY" /tmp/face_blur.py "$V" "$HQ" "$DRAW"
echo "rc=$? elapsed=${SECONDS}s"
ls -la "$HQ"
# versao compacta <30MB pra celular
OUT="/mnt/c/Users/Felipe/Downloads/Cury-VilaLobos-FINAL.mp4"
ffmpeg -y -i "$HQ" -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart "$OUT" 2>&1 | tail -1
cp "$HQ" "/mnt/c/Users/Felipe/Downloads/Cury-VilaLobos-FINAL-HQ.mp4"
ls -la "/mnt/c/Users/Felipe/Downloads/Cury-VilaLobos-FINAL.mp4" "/mnt/c/Users/Felipe/Downloads/Cury-VilaLobos-FINAL-HQ.mp4"
# quadros de verificacao
O="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b6d3f2c9-6980-4cfd-be30-a00fab1002d7/scratchpad"
for s in 2 22 27 40 52; do ffmpeg -y -ss "$s" -i "$HQ" -frames:v 1 "$O/fin_$s.jpg" 2>/dev/null; done
ls -la "$O"/fin_*.jpg
echo "=== FIM-FINAL ==="
