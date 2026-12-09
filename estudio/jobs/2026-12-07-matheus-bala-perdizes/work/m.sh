cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
for X in 0.7 0.9 1.1; do EXTRA=$X $P audio3.py >/dev/null; echo X=$X; ffmpeg -hide_banner -i mix_v2.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak:)"; done
