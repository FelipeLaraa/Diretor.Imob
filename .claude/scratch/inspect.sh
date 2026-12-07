#!/bin/bash
V="/mnt/c/Users/Felipe/Downloads/WhatsApp Video 2026-11-04 at 09.29.49.mp4"
echo "=== EXISTE? ==="
ls -la "$V" 2>&1 | head -2
echo "=== FFPROBE ==="
ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,codec_name,width,height,channels,sample_rate -of default=noprint_wrappers=1 "$V" 2>&1
echo "=== TRANSCRIBE CLI (tail) ==="
sed -n '660,780p' "$HOME/.local/share/editonny/engine/helpers/transcribe.py"
