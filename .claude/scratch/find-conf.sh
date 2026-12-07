#!/bin/bash
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1"
echo "=== arquivos que contem settingsHash ==="
grep -rl "settingsHash" "$P" 2>/dev/null | head
echo "=== como project_contract acha a confirmacao ==="
E="$HOME/.local/share/editonny/engine"
sed -n "180,210p" "$E/helpers/project_contract.py"
echo "FIM"
