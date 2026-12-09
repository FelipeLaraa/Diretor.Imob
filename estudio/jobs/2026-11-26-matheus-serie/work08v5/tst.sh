#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work08v5
export PIECE=08v5
~/.local/share/editonny/engine/.venv/bin/python build.py < /dev/null || exit 1
mkdir -p test; rm -f test/*.png
node ov/render.js times "$1" x test < /dev/null 2>&1 | tail -5
