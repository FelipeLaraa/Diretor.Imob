#!/bin/bash
B="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project/build.py"
E="$HOME/.local/share/editonny/engine"
echo "########## tipos de animacao + params no build.py ##########"
grep -nE "type.*==.*'(label|stamp|counter|checklist|steps|notification|polaroid|hud|lettering)'|params\.get|a\.get\('|anim\.get\('|def .*animation|require.*param" "$B" 2>/dev/null | head -60
echo ""
echo "########## procura schema/registry de templates ##########"
grep -rln "price_tag\|impact_word" "$E" 2>/dev/null | head
echo "--- block-direction.md (cards) ---"
sed -n '1,70p' "$E/references/block-direction.md" 2>/dev/null
