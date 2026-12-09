cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
EXTRA=1.1 $P audio4.py | tail -1 >/dev/null
CRF=19 MAXRATE=6M $P video4.py
cd ..
ls -l final_v3.mp4
ffmpeg -hide_banner -i final_v3.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak:)"
ffprobe -v error -show_entries format=duration:stream=r_frame_rate,width,height -of csv=p=0 final_v3.mp4
ffmpeg -y -v error -i final_v3.mp4 -vf "select='not(mod(n,30))',scale=216:-1,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=18:x=4:y=4,tile=10x3" -frames:v 1 -vsync 0 contact_v3.jpg
ffmpeg -y -v error -i final_v3.mp4 -vn -ac 1 -ar 16000 work/fa3.wav
cd work
ffmpeg -hide_banner -i fa3.wav -af silencedetect=n=-45dB:d=0.2 -f null - 2>&1 | grep -o "silence_[a-z]*: [0-9.]*" | paste -sd' '
