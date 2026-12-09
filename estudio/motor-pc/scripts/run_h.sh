cd ~/Downloads/editonny/2026-12-08-gato-perdizes/work
sed -i 's/5.63,7.43,9.53,11.9\]/5.6,7.43,9.53,11.85]/' audio.py
PY=~/.local/share/editonny/engine/.venv/bin/python
EXTRA=1.3 $PY audio.py | head -1 && CRF=19 MAXRATE=6M $PY video.py | tail -1
cd ..; cp final.mp4 final_v2.mp4; ls -l final_v2.mp4
ffmpeg -hide_banner -i final_v2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E "I:|Peak:|LRA:"
ffmpeg -hide_banner -t 12.9 -i final_v2.mp4 -af silencedetect=n=-30dB:d=0.3 -f null - 2>&1 | grep -c silence_start
