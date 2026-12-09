cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
$P audio3.py
ffmpeg -hide_banner -i mix_v2.wav -af ebur128=peak=true -f null - 2>&1 | tail -12
ffprobe -v error -show_entries stream=r_frame_rate,nb_frames -of csv=p=0 ../in/perdizes.mp4
