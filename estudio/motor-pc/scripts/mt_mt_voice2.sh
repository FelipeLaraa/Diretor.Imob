set -e
W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
cd $W
PY=~/.local/share/editonny/engine/.venv/bin/python
cat > vjoin.py <<'EOT'
import subprocess, json, wave
GAP=0.22; LEAD=0.15
durs=[]
inputs=[]
for i in range(1,11):
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"tts/{i:02d}.wav"]).decode())
    durs.append(d)
starts=[]; t=LEAD
for d in durs:
    starts.append(round(t,3)); t+=d+GAP
total=t-GAP
json.dump({"starts":starts,"durs":durs,"voice_end":total},open("vtimes.json","w"))
# build with adelay + amix
cmd=["ffmpeg","-y","-loglevel","error"]
for i in range(1,11): cmd+=["-i",f"tts/{i:02d}.wav"]
fc=";".join(f"[{i}:a]adelay={int(s*1000)}:all=1[a{i}]" for i,s in enumerate(starts))
fc+=";"+"".join(f"[a{i}]" for i in range(10))+"amix=inputs=10:normalize=0:duration=longest[o]"
cmd+=["-filter_complex",fc,"-map","[o]","-ar","44100","-ac","1","voice.wav"]
subprocess.check_call(cmd)
print(starts,total)
EOT
$PY vjoin.py
cat > wh.py <<'EOT'
import json
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("voice.wav",language="pt",word_timestamps=True,beam_size=5)
W=[]
for s in seg:
    for w in s.words: W.append({"w":w.word.strip(),"s":round(w.start,3),"e":round(w.end,3)})
json.dump(W,open("words_voice.json","w"),ensure_ascii=False)
print(" ".join(x["w"] for x in W))
EOT
$PY wh.py
