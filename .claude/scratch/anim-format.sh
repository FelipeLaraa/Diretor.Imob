#!/bin/bash
B="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project/build.py"
echo "=== build.py: leitura de animations ==="
grep -nE "animations|'at'|\"at\"|'exit'|'params'|template|'type'|a\[|an\[|\.get\('at'\)|\.get\('params'\)|render_visuals|visuals" "$B" 2>/dev/null | head -40
echo ""
echo "=== project-template/project.json (default) ==="
cat "$HOME/.local/share/editonny/engine/project-template/project.json"
