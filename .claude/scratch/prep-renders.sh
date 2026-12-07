#!/bin/bash
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
SRC="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b6d3f2c9-6980-4cfd-be30-a00fab1002d7/images"
cp "$SRC/3.jpg" "$P/assets/fachada.jpg"
cp "$SRC/4.jpg" "$P/assets/academia.jpg"
cp "$SRC/5.jpg" "$P/assets/jardim.jpg"
cp "$SRC/6.jpg" "$P/assets/pet.jpg"
echo "=== assets ==="; ls -la "$P/assets"/*.jpg "$P/assets"/*.png 2>&1
for f in fachada academia jardim pet; do echo -n "$f: "; ffprobe -v error -show_entries stream=width,height -of csv=p=0:s=x "$P/assets/$f.jpg" 2>&1; done
echo ""
echo "=== custom scenes no build.py (schema) ==="
B="$P/build.py"
grep -nE "cfg.get\('scenes'\)|config\.get\('scenes'\)|'overPerson'|'hidesCaptions'|custom scene|def .*scene|scenes\b|'file'|'track'|person.webm|person_cutout" "$B" 2>/dev/null | head -30
