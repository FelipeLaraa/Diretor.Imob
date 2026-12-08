cd ~/Downloads/editonny/2026-12-08-gato-perdizes/work
sed -i 's|(T\[2\],3.4)|(T[2],104/30)|' audio.py; grep -n "104/30" audio.py
PY=~/.local/share/editonny/engine/.venv/bin/python
EXTRA=1.3 $PY audio.py | grep cuts && CRF=19 MAXRATE=6M $PY video.py | tail -1
cd ..; cp final.mp4 final_v2.mp4; ls -l final_v2.mp4
ffmpeg -hide_banner -i final_v2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E "I:|Peak:|LRA:"
ffmpeg -y -v error -i final_v2.mp4 -vf "fps=2,scale=216:384,tile=10x6" -frames:v 1 contact_v2.jpg
ffmpeg -y -v error -ss 16.5 -t 0.9 -i final_v2.mp4 -vf "fps=30,scale=135:240,drawtext=text='%{n}':fontcolor=yellow:fontsize=16:x=4:y=4,tile=14x2" -frames:v 1 v2/kit.jpg
cp v2/kit.jpg /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/kit.jpg
