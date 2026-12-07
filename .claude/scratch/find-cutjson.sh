#!/bin/bash
E="$HOME/.local/share/editonny/engine"
echo "=== quem escreve transcripts/cut.json ==="
grep -rniE "transcripts/cut\.json|cut\.json|cut_transcript|remap.*transcript|transcripts.*cut" "$E/helpers" 2>/dev/null | grep -iE "write|save|dump|cut\.json|out" | head -20
echo "=== build.py words/cut deps ==="
grep -niE "cut\.json|transcripts|align_words|waveform_words|cut_timeline" "$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project/build.py" 2>/dev/null | head -20
echo "=== arquivos no edit/ e transcripts/ ==="
ls -1 "$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
echo "--- transcripts/ ---"
ls -1 "$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit/transcripts"
