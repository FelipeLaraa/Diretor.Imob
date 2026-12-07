#!/bin/bash
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
echo "=== SEGMENTOS DO CORTE (tempos) ==="
python3 - "$EDIT/transcripts/cut.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
for s in d.get("segments", []):
    print(f"[{s['start']:6.2f}-{s['end']:6.2f}] {s['text'].strip()}")
PY
echo ""
echo "=== IMAGENS RECEBIDAS ==="
for f in "/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/40d5ef81-5da1-470c-bdcc-93eb5c1d6275/images/1.png" "/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/40d5ef81-5da1-470c-bdcc-93eb5c1d6275/images/2.webp"; do
  if [ -f "$f" ]; then echo "$f"; ffprobe -v error -show_entries stream=width,height -of default=noprint_wrappers=1 "$f" 2>&1; else echo "FALTA: $f"; fi
done
