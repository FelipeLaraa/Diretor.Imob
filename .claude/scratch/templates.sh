#!/bin/bash
T="$HOME/.local/share/editonny/engine/helpers/visuals/templates"
echo "=== TEMPLATES DISPONIVEIS ==="
ls -1 "$T" | grep -v pycache | grep '\.py$'
echo ""
for f in price_tag label counter checklist notification stamp; do
  if [ -f "$T/$f.py" ]; then
    echo "########## $f.py (params) ##########"
    grep -nE "PARAMS|param|required|default|'text'|'price'|'items'|'label'|'title'|'value'|'prefix'|'subtitle'|'body'|region|duration" "$T/$f.py" 2>/dev/null | head -25
    echo ""
  fi
done
