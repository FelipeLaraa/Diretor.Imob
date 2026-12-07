#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
ENGINE="$HOME/.local/share/editonny/engine"
V="/mnt/c/Users/Felipe/Downloads/WhatsApp Video 2026-11-04 at 09.29.49.mp4"
OUT="$HOME/editonny-jobs/cury-tenor"
mkdir -p "$OUT"
cd "$ENGINE" || exit 1
uv run python helpers/transcribe.py "$V" --edit-dir "$OUT" --language pt --prompt "Cury, Cidade Villa Lobos, Jaguaré, Parque Villa-Lobos, decorado, WhatsApp"
echo "transcribe exit: $?"
echo "=== ARQUIVOS ==="
ls -la "$OUT"
