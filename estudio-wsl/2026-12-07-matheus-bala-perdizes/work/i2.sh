cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
n=1
while IFS= read -r l; do ~/.local/bin/edge-tts --voice pt-BR-AntonioNeural --rate=+25% --text "$l" --write-media tts_raw/t$n.mp3 2>&1 | tail -1; ffmpeg -y -v error -i tts_raw/t$n.mp3 -ac 1 -ar 44100 tts_raw/t$n.wav; n=$((n+1)); done < <(tr -d '\r' < t.txt)
$P trim_t.py
$P wl_t.py
