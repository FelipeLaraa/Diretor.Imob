#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work08v5
i=0
while IFS= read -r line; do
  i=$((i+1)); n=$(printf %02d $i)
  ~/.local/bin/edge-tts --voice pt-BR-AntonioNeural --rate=+25% --text "$line" --write-media tts_raw/$n.mp3 < /dev/null
  ffmpeg -y -v error -i tts_raw/$n.mp3 -ar 44100 -ac 1 tts_raw/$n.wav < /dev/null
done < <(tr -d '\r' < lines.txt)
sed -i 's/range(1,15)/range(1,14)/' trim.py
sed -i 's/N=14/N=13/' vj.py
python3 - <<'PY'
PY
~/.local/share/editonny/engine/.venv/bin/python trim.py < /dev/null
~/.local/share/editonny/engine/.venv/bin/python vj.py < /dev/null
cat vtimes.json; echo
ffmpeg -hide_banner -i voice.wav -af silencedetect=n=-35dB:d=0.3 -f null - < /dev/null 2>&1 | grep -i silence
echo SD done
