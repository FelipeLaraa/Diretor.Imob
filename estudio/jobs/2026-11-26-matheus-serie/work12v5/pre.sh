#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work12v5
export PIECE=12v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY anchors.py < /dev/null || exit 1
$PY build.py < /dev/null || exit 1
rm -rf test; mkdir -p test
node ov/render.js times "$1" 0 test < /dev/null 2>&1 | head -20
ls test
