cd ~/Downloads/editonny/2026-12-08-gato-perdizes/work
PY=~/.local/share/editonny/engine/.venv/bin/python
time CRF=19 MAXRATE=6M $PY video.py
cd ..; cp final.mp4 final_v2.mp4; ls -l final_v2.mp4
ffmpeg -hide_banner -i final_v2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep -E "I:|Peak|LRA:"
ffprobe -v error -show_entries format=duration -of csv=p=0 final_v2.mp4
ffmpeg -y -v error -i final_v2.mp4 -vf "fps=2,scale=216:384,tile=10x6" -frames:v 1 v2/contact_v2.jpg
ffmpeg -y -v error -ss 0 -t 13.4 -i final_v2.mp4 -vf "fps=6,scale=216:384,tile=12x7" -frames:v 1 v2/hook_v2.jpg
# silencedetect on hook voice (use voice-only track: mix has trilha; test on mix and on voice)
ffmpeg -hide_banner -t 13.3 -i final_v2.mp4 -af silencedetect=n=-30dB:d=0.25 -f null - 2>&1 | grep silence
echo ---voice only
for n in 1 2 3 4 5 6; do :; done
cp final_v2.mp4 v2/contact_v2.jpg /mnt/c/Users/Felipe/ 
