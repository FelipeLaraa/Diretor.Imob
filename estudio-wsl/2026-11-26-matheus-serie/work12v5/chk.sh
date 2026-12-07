#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work12v5
export PIECE=12v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY anchors.py < /dev/null | head -1
$PY build.py < /dev/null
node ov/render.js chk 0 1013 x < /dev/null 2>&1 | tail -60
