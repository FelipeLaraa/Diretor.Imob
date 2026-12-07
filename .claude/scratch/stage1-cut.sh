#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
E="$HOME/.local/share/editonny/engine"
EDIT="$HOME/Downloads/editonny/2026-11-04-my-video/project/v001/edit"
V="/mnt/c/Users/Felipe/Downloads/IMG_1494.MOV"
run(){ echo "===== $* ====="; "$@"; echo "exit: $?"; echo; }

run uv run --directory "$E" python helpers/transcribe.py "$V" --edit-dir "$EDIT" --language auto --prompt "Cury, Cidade Villa Lobos, Jaguaré, Parque Villa-Lobos, decorado"
run uv run --directory "$E" python helpers/pack_transcripts.py --edit-dir "$EDIT"
run uv run --directory "$E" python helpers/assemble_cut.py --edit-dir "$EDIT" --format vertical
echo "=== EDL gerado? ==="; ls -la "$EDIT"/edl*.json 2>&1; echo
run uv run --directory "$E" python helpers/render_cut.py "$EDIT/edl.json"
echo "=== cut.mp4 ? ==="; ls -la "$EDIT/cut.mp4" 2>&1
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$EDIT/cut.mp4" 2>&1
echo
run uv run --directory "$E" python helpers/pack_transcripts.py --edit-dir "$EDIT" --cut
run uv run --directory "$E" python helpers/align_words.py "$EDIT"
run uv run --directory "$E" python helpers/verify_cut.py "$EDIT/edl.json" "$EDIT/cut.mp4" --report-only
echo "===== FIM STAGE1 ====="
