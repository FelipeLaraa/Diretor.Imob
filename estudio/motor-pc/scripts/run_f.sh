cd ~/Downloads/editonny/2026-12-08-gato-perdizes/work
PY=~/.local/share/editonny/engine/.venv/bin/python
EXTRA=1.3 $PY audio.py >/dev/null && CRF=19 MAXRATE=6M $PY video.py | tail -1
cd ..; cp final.mp4 final_v2.mp4; ls -l final_v2.mp4
ffmpeg -hide_banner -i final_v2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E "I:|Peak:|LRA:"
