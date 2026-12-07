#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
E="$HOME/.local/share/editonny/engine"
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
run(){ echo "===== $* ====="; "$@"; echo "exit: $?"; echo; }

echo "### edita EDL: r008 start -> 18.05 (remove pausa 0.78s)"
python3 - "$EDIT/edl.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
for r in d["ranges"]:
    if r["id"] == "r008":
        print("antes r008:", r["start"], r["end"]); r["start"] = 18.05; print("depois:", r["start"])
json.dump(d, open(p, "w"), ensure_ascii=False, indent=2)
PY

run uv run --directory "$E" python helpers/render_cut.py "$EDIT/edl.json"
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$EDIT/cut.mp4" 2>&1
run uv run --directory "$E" python helpers/verify_cut.py "$EDIT/edl.json" "$EDIT/cut.mp4" --report-only
run uv run --directory "$E" python helpers/transcribe.py "$EDIT/cut.mp4" --edit-dir "$EDIT" --language auto --force --prompt "Cury, Cidade Villa Lobos, Jaguaré, Parque Villa-Lobos, decorado"
run uv run --directory "$E" python helpers/align_words.py "$EDIT"
run uv run --directory "$E" python helpers/captions.py --edit-dir "$EDIT" --from cut --max-words 3 --replace "turno=tour no" -o "$EDIT/captions.json"
echo "===== FIM ====="
