#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work13v5
V=out13.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,duration,nb_frames -of csv=p=0 $V
ls -la $V
ffmpeg -hide_banner -i $V -af ebur128=peak=true -f null - < /dev/null 2>&1 | tail -12 | grep -E "I:|LRA:|Peak:"
echo SD voice.wav -35 d=0.3:
ffmpeg -hide_banner -i voice.wav -af silencedetect=n=-35dB:d=0.3 -f null - < /dev/null 2>&1 | grep silence_
echo SD final -45 d=0.25:
ffmpeg -hide_banner -i $V -af silencedetect=n=-45dB:d=0.25 -f null - < /dev/null 2>&1 | grep silence_
ffmpeg -y -v error -i $V -vn -ar 16000 -ac 1 final_a.wav < /dev/null
~/.local/share/editonny/engine/.venv/bin/python whf2.py < /dev/null 2>&1 | tail -20
~/.local/share/editonny/engine/.venv/bin/python whf.py < /dev/null 2>&1 | tail -2
