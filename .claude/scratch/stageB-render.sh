#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project"
cd "$P" || exit 1
run(){ echo "===== $* ====="; "$@"; echo "exit: $?"; echo; }

run python3 build.py prepare
run python3 build.py compose
run python3 build.py hf lint
run python3 build.py hf render --quality draft --output renders/captioned_draft.mp4
echo "=== renders ==="; ls -la "$P/renders" 2>&1
ffprobe -v error -show_entries format=duration -show_entries stream=width,height -of default=noprint_wrappers=1 "$P/renders/captioned_draft.mp4" 2>&1
echo "===== FIM ====="
