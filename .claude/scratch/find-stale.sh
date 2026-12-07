#!/bin/bash
E="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
echo "=== onde nasce 'Confirmation is stale' ==="
grep -rnE "Confirmation is stale|present the new summary|settingsHash|sourceIdentityHash" "$E"/helpers/*.py "$E"/project-template/*.py 2>/dev/null | head -20
echo "=== arquivos json do job (confirmation/workspace) ==="
find "$P/.." -maxdepth 3 -name "*.json" 2>/dev/null | grep -iE "confirm|workspace|summary|inspect|settings" | head
echo "=== como se confirma (grep def cmd / argparse workspace) ==="
grep -rnE "def cmd_|add_parser\(|'confirm'|'revise'|'init'|stale" "$E/helpers/workspace.py" 2>/dev/null | head -30
echo "FIM"
