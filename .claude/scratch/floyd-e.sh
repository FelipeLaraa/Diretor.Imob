J=~/Downloads/editonny/2026-11-12-floyd-jaguare
echo "== src 9395 2.3-5.0 silencio -35dB d=0.06"
ffmpeg -hide_banner -nostats -ss 2.3 -t 2.7 -i $J/sdr/IMG_9395.mp4 -af silencedetect=n=-35dB:d=0.06 -f null - 2>&1 </dev/null | grep -oE "silence_(start|end): [0-9.]+" | awk '{printf "%s %.2f\n",$1,$2+2.3}'
echo "== energia a cada 50ms (dB) 2.3-4.6"
ffmpeg -hide_banner -nostats -ss 2.3 -t 2.3 -i $J/sdr/IMG_9395.mp4 -af "asetnsamples=2400,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level" -f null - 2>&1 </dev/null | grep -oE "pts_time:[0-9.]+|RMS_level=-?[0-9.]+" | paste - - | awk -F'[:=\t ]+' '{printf "%.2f %s\n",$2+2.3,$4}' | tr '\n' ' '
echo
PY=~/.local/share/editonny/engine/.venv/bin/python
ffmpeg -v error -y -ss 2.3 -t 3.7 -i $J/sdr/IMG_9395.mp4 -vn -ac 1 -ar 16000 /tmp/e.wav </dev/null
$PY - <<'P'
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
s,_=m.transcribe("/tmp/e.wav",language="pt",word_timestamps=True,initial_prompt="Eh, é, hum, procura, é, ter uma")
print(" ".join(f"{w.word.strip()}@{w.start+2.3:.2f}-{w.end+2.3:.2f}" for x in s for w in x.words))
P
