#!/bin/bash
echo "=== imagens recentes na Downloads (hoje) ==="
find "/mnt/c/Users/Felipe/Downloads" -maxdepth 2 -type f \( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.webp" \) -newermt "2026-11-04 10:30" 2>/dev/null | head -40
echo "=== imagens desta sessao (anexos) ==="
find "/mnt/c/Users/Felipe/AppData/Local/Temp/claude" -maxdepth 4 -type d -iname images 2>/dev/null | while read d; do echo "DIR $d"; ls -la "$d" 2>/dev/null; done | head -40
echo "=== where/placement no build.py ==="
B="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/build.py"
grep -nE "def placement|'where'|\"where\"|'top'|'bottom'|'center'|top_band|safeArea|caption.*region|def .*caption|band" "$B" 2>/dev/null | head -30
