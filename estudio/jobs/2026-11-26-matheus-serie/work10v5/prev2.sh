cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work10v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY anchors.py < /dev/null | head -1
$PY build.py < /dev/null
rm -rf test2
node ov/render.js times "$1" 0 test2 < /dev/null
ls test2 | wc -l
