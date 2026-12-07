#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
E="$HOME/.local/share/editonny/engine"
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
run(){ echo "===== $* ====="; "$@"; echo "exit: $?"; echo; }

echo "### refina EDL (tira pausas internas/respiros)"
run uv run --directory "$E" python helpers/waveform_cut.py "$EDIT/edl.json" -o "$EDIT/edl.json"
echo "### re-render cut"
run uv run --directory "$E" python helpers/render_cut.py "$EDIT/edl.json"
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$EDIT/cut.mp4" 2>&1
echo "### verifica"
run uv run --directory "$E" python helpers/verify_cut.py "$EDIT/edl.json" "$EDIT/cut.mp4" --report-only
echo "### transcreve o CORTE -> transcripts/cut.json"
run uv run --directory "$E" python helpers/transcribe.py "$EDIT/cut.mp4" --edit-dir "$EDIT" --language auto --prompt "Cury, Cidade Villa Lobos, Jaguaré, Parque Villa-Lobos, decorado"
echo "### align words"
run uv run --directory "$E" python helpers/align_words.py "$EDIT"
echo "### arquivos"
ls -1 "$EDIT"; echo "--- transcripts ---"; ls -1 "$EDIT/transcripts"
echo "### captions --help"
uv run --directory "$E" python helpers/captions.py --help 2>&1 | head -40
echo "===== FIM ====="
