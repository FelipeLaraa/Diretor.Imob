cd ~/Downloads/editonny/2026-11-26-matheus-serie/work06v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY anchors.py >/dev/null; $PY build.py
export PIECE=06v5
node ov/render.js chk 0 980 x | tail -60
