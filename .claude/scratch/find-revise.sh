#!/bin/bash
E="$HOME/.local/share/editonny/engine"
echo "=== valores validos de visuals.scenes/transitions ==="
grep -nE "scenes|transitions|backgroundTreatment|_choice|allowed|'on'|'auto'|'custom'|'curated'" "$E/helpers/project_contract.py" 2>/dev/null | grep -iE "scene|transition|choice|on|auto|custom|curated|background" | head -25
echo ""
echo "=== workspace revise/confirm (assinaturas e campos) ==="
grep -nE "def (revise|confirm|cmd_revise|cmd_confirm)|changes|--changes|parentSettingsHash|scope|delta|load_json|read_json" "$E/helpers/workspace.py" 2>/dev/null | head -40
