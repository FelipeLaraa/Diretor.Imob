#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work08v5
ffmpeg -hide_banner -i out08.mp4 -af ebur128=peak=true -f null - < /dev/null 2>&1 | tail -14
cat > whf2.py <<'PY'
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("final_a.wav",language="pt",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
for s in seg: print(round(s.start,2),round(s.end,2),s.text)
PY
~/.local/share/editonny/engine/.venv/bin/python whf2.py < /dev/null 2>&1 | tail -15
