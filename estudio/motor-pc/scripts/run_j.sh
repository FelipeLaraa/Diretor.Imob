cd ~/Downloads/editonny/2026-12-08-gato-perdizes
ls work/fonts; PY=~/.local/share/editonny/engine/.venv/bin/python; $PY -c "import PIL;print(PIL.__version__)"
ffmpeg -y -v error -ss 0.5 -i in/gato-3d.mp4 -frames:v 1 v2/still.png
