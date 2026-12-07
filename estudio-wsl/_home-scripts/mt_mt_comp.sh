W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
cp /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/mt_audio.py $W/audio.py
cp /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/mt_comp.py $W/comp.py
PY=~/.local/share/editonny/engine/.venv/bin/python
[ "$1" = "audio" ] && $PY $W/audio.py
mkdir -p ~/Downloads/editonny/2026-11-26-matheus-serie
python3 $W/comp.py $W/v03_nocrop.mp4
ls -la $W/v03_nocrop.mp4
