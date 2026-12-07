#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
export DEBIAN_FRONTEND=noninteractive
LOG=/tmp/libs.log
PKGS="libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libatspi2.0-0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libpango-1.0-0 libcairo2 libasound2"
echo "### apt update"; sudo apt-get update -y > "$LOG" 2>&1; echo "update exit $?"
for p in $PKGS; do
  if sudo apt-get install -y "$p" >> "$LOG" 2>&1; then echo "ok $p";
  elif sudo apt-get install -y "${p}t64" >> "$LOG" 2>&1; then echo "ok ${p}t64";
  else echo "FALHOU $p"; fi
done
echo "### RE-RENDER"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project"
cd "$P" || exit 1
python3 build.py hf render --quality draft --output renders/captioned_draft.mp4 2>&1 | tail -15
echo "render exit: ${PIPESTATUS[0]}"
echo "=== renders ==="; ls -la "$P/renders" 2>&1
ffprobe -v error -show_entries format=duration -show_entries stream=width,height -of default=noprint_wrappers=1 "$P/renders/captioned_draft.mp4" 2>&1
echo "===== FIM ====="
