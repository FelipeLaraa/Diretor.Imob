#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
E="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
cd "$P" || exit 1
echo "=== comandos workspace ==="
python3 "$E/helpers/workspace.py" --help 2>&1 | head -40
echo "=== arquivos de confirmacao no job ==="
find "$P/.." -maxdepth 2 -name "confirmation.json" -o -name "inspection.json" -o -name "delta.json" 2>/dev/null
echo "FIM"
