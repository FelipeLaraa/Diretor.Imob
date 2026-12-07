#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
ENGINE="$HOME/.local/share/editonny/engine"
J=$HOME/Downloads/editonny/2026-11-16-matheus-corretor
for n in v1 v2; do
  D=$J/$n; mkdir -p $D
  ffprobe -v error -show_entries format=duration:stream=codec_name,color_transfer,width,height -of compact $J/bruto/$n.MOV
  ffmpeg -y -v error -i $J/bruto/$n.MOV -vn -ac 1 -ar 16000 $D/audio.wav
  SECONDS=0
  (cd "$ENGINE" && uv run python helpers/transcribe.py $D/audio.wav --edit-dir $D --language auto 2>&1 | tail -3)
  echo "$n transcribe=${SECONDS}s"
done
find $J/v1 $J/v2 -type f | head -20
