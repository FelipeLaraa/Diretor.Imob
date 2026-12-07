cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work10v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY anchors.py < /dev/null | head -3
$PY build.py < /dev/null
rm -rf test; 
node ov/render.js times "$1" 0 test < /dev/null
ls test
