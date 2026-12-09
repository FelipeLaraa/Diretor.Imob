cd ~/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
ffmpeg -hide_banner -i mix_v2.wav -af astats=metadata=1:reset=48000,ametadata=print:key=lavfi.astats.Overall.RMS_level -f null - 2>&1 | grep RMS | awk '{printf "%s ",$0} END{print ""}' | sed 's/lavfi.astats.Overall.RMS_level=//g'
ffmpeg -y -v error -ss 13.5 -t 11 -i mix_v2.wav seg.wav
$P - <<'Q'
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("seg.wav",language="pt",word_timestamps=True,beam_size=5,condition_on_previous_text=False,vad_filter=False)
print(" ".join(f"{w.word.strip()}@{w.start+13.5:.2f}-{w.end+13.5:.2f}" for s in seg for w in s.words))
Q
