#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
E="$HOME/.local/share/editonny/engine"
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
echo "=== suggest_visuals --help ==="
uv run --directory "$E" python helpers/suggest_visuals.py --help 2>&1 | head -20
echo ""
echo "=== SUGESTOES ==="
uv run --directory "$E" python helpers/suggest_visuals.py --edit-dir "$EDIT" --json 2>&1 | tail -1 | python3 -m json.tool 2>/dev/null || uv run --directory "$E" python helpers/suggest_visuals.py --edit-dir "$EDIT" 2>&1 | head -60
