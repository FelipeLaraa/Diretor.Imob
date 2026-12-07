#!/bin/bash
E="$HOME/.local/share/editonny/engine"
B="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project/build.py"
echo "=== origem do erro ==="
grep -rn "were not confirmed\|Additional scenes" "$E" "$B" 2>/dev/null | head
echo "=== contexto (engine) ==="
grep -rln "were not confirmed" "$E" 2>/dev/null | head -1
echo "=== workspace revise/confirm --help ==="
python3 "$HOME/.local/share/editonny/scripts/editonny.py" workspace --help 2>&1 | head -40
