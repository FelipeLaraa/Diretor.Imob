cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
$P patch4.py && grep -n "mix_v" video4.py | head
for X in 0.9 1.1 1.3; do EXTRA=$X $P audio4.py | tail -4; ffmpeg -hide_banner -i mix_v3.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak:)"; done
