#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
ENGINE="$HOME/.local/share/editonny/engine"
J=$HOME/Downloads/editonny/2026-11-09-atmosfera-jaguare-rapido
for n in 3-ERROS SURPRESAS UM-DIA; do
  D=$J/$n; mkdir -p $D/handoff
  ffprobe -v error -show_entries format=duration:stream=codec_name,color_transfer -of compact "/mnt/c/Users/Felipe/Downloads/Atmosfera-brutos/$n.MOV" | head -3
  ffmpeg -y -v error -i "/mnt/c/Users/Felipe/Downloads/Atmosfera-brutos/$n.MOV" -vn -ac 1 -ar 16000 $D/audio.wav
  SECONDS=0
  (cd "$ENGINE" && uv run python helpers/transcribe.py $D/audio.wav --edit-dir $D --language pt --prompt "Cury, Atmosfera, Jaguaré, USP, UNIP, Parque Villa-Lobos, beliche, brinquedoteca, pet place" 2>&1 | tail -2)
  echo "$n transcribe=${SECONDS}s"
done
find $J -name "*.json" | head
