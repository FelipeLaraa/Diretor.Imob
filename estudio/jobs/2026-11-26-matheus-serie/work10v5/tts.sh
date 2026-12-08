cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work10v5
n=0
while IFS= read -r line; do n=$((n+1)); f=$(printf "%02d" $n)
 ~/.local/bin/edge-tts --voice pt-BR-AntonioNeural --rate=+25% --text "$line" --write-media tts_raw/$f.mp3 < /dev/null
 ffmpeg -y -v error -i tts_raw/$f.mp3 -ar 44100 -ac 1 tts_raw/$f.wav < /dev/null
done < lines.txt
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY trim.py < /dev/null
$PY vj.py < /dev/null
cat vtimes.json
ffmpeg -hide_banner -i voice.wav -af silencedetect=n=-35dB:d=0.3 -f null - < /dev/null 2>&1 | grep silence_
echo SDdone
$PY whl.py < /dev/null 2>&1 | tail -16
