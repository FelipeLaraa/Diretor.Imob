#!/bin/bash
E="$HOME/.local/share/editonny/engine"
T="$E/project-template"
B="$T/build.py"
echo "=== project-template arquivos ==="
ls "$T" 2>&1 | head
echo "=== tools/ ==="
ls "$E"/tools 2>/dev/null; find "$E" -name "person_cutout*" 2>/dev/null
echo "=== build.py copiado no init? (grep no engine) ==="
grep -rniE "project-template|copytree|shutil.copy" "$E"/*.py "$E"/scripts/*.py "$E"/helpers/*.py 2>/dev/null | grep -i template | head
echo "=== cenas premium: greenScreen/overPerson/person.webm ==="
grep -nE "greenScreen|overPerson|person.webm|person_cutout|def scenes|backgrounds_contain|evidence.*file" "$B" | head -30
echo "=== FONTS_CSS + caption css (pra fonte Anton) ==="
grep -nE "FONTS_CSS|@font-face|\.cap\{|font-family:Montserrat|Anton" "$B" | head
echo "=== STYLES assinatura (fim amber) ==="
grep -noE "sceneUsesStyleBackground=True\)\}" "$B"
echo "=== style lido de onde no project.json ==="
grep -nE "STYLES\[|style.*=.*project|\['style'\]|get\('style'" "$B" | head
echo "FIM-INV"
