#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
cd "$P" || exit 1
echo "### checagens"
echo "animations:"; python3 -c "import json;print(len(json.load(open('project.json'))['animations']),'| visuals:',json.load(open('project.json'))['workflow']['visuals']['scenes'])"
echo "planta:"; ls -la "$P/assets/planta.png" 2>&1 | head -1
echo "### prepare + compose + render"
python3 build.py prepare 2>&1 | tail -2
python3 build.py compose 2>&1 | tail -5
echo "compose exit: ${PIPESTATUS[0]}"
python3 build.py hf render --quality draft --output renders/cards_draft.mp4 2>&1 | tail -10
echo "render exit: ${PIPESTATUS[0]}"
ls -la "$P/renders/cards_draft.mp4" 2>&1
ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,width,height -of default=noprint_wrappers=1 "$P/renders/cards_draft.mp4" 2>&1
echo "===== FIM ====="
