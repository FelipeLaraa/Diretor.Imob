cd ~/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
ffprobe -v error -show_entries format=duration -of csv=p=0 per.wav ../in/perdizes.mp4 ../in/nagami.mp4
ls ~/.local/share/editonny/engine/.venv/bin/python
~/.local/share/editonny/engine/.venv/bin/python wp.py
ffmpeg -hide_banner -i per.wav -af silencedetect=n=-38dB:d=0.25 -f null - 2>&1 | grep -o "silence_[a-z]*: [0-9.]*" | paste -sd' '
