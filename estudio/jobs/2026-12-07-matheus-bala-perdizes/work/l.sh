cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
$P audio3.py | tail -3
ffmpeg -hide_banner -i mix_v2.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
time $P video3.py
ls -l ../final_v2.mp4
