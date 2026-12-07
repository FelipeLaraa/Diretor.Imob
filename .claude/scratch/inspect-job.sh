#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
V="/mnt/c/Users/Felipe/Downloads/IMG_1494.MOV"
ED="$HOME/.local/share/editonny/scripts/editonny.py"
echo "=== INSPECT ==="
python3 "$ED" inspect "$V" 2>&1
echo "inspect exit: $?"
