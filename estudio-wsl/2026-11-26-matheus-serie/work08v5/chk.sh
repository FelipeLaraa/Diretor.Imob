#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work08v5
export PIECE=08v5
node ov/render.js chk "$1" "$2" x < /dev/null 2>&1 | tail -40
