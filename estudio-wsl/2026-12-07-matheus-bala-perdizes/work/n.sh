cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
EXTRA=1.1 $P audio3.py >/dev/null
CRF=19 MAXRATE=6M $P video3.py
cd ..
ls -l final_v2.mp4
ffmpeg -hide_banner -i final_v2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak:)"
ffprobe -v error -show_entries format=duration:stream=r_frame_rate,width,height -of csv=p=0 final_v2.mp4
ffmpeg -y -v error -i final_v2.mp4 -vf "select='not(mod(n,30))',scale=216:-1,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=18:x=4:y=4,tile=10x4" -frames:v 1 -vsync 0 contact_v2.jpg
ffmpeg -y -v error -i final_v2.mp4 -vn -ac 1 -ar 16000 work/fa.wav
cd work
$P - <<'Q'
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("fa.wav",language="pt",word_timestamps=True,beam_size=5)
print(" ".join(f"{w.word.strip()}@{w.start:.2f}" for s in seg for w in s.words))
Q
