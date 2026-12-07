#!/bin/bash
E="$HOME/.local/share/editonny/engine"
echo "=== erro / dolby ==="
grep -rn "Dynamic Dolby metadata needs" "$E" 2>/dev/null | head
echo "=== hable / tonemap ==="
grep -rniE "hable|tonemap|zscale" "$E/helpers" 2>/dev/null | head -20
echo "=== schema color (conversion) ==="
grep -rniE "conversion|\"sdr\"|'sdr'|hdr.*sdr|color.*mode|CONVERSIONS|allowed.*conversion" "$E/helpers/project_contract.py" 2>/dev/null | head -30
