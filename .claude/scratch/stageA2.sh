#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
E="$HOME/.local/share/editonny/engine"
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
run(){ echo "===== $* ====="; "$@"; echo "exit: $?"; echo; }

cp "$EDIT/edl.json" "$EDIT/edl.backup.json"
echo "### refina EDL -> edl.trim.json"
run uv run --directory "$E" python helpers/waveform_cut.py "$EDIT/edl.json" -o "$EDIT/edl.trim.json"
echo "### diff tamanho"
python3 -c "import json;a=json.load(open('$EDIT/edl.json'));b=json.load(open('$EDIT/edl.trim.json'));print('intervalos antes/depois:',len(a.get('intervals',a) if isinstance(a,dict) else a), len(b.get('intervals',b) if isinstance(b,dict) else b))" 2>&1
mv "$EDIT/edl.trim.json" "$EDIT/edl.json"
echo "### re-render"
run uv run --directory "$E" python helpers/render_cut.py "$EDIT/edl.json"
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$EDIT/cut.mp4" 2>&1
echo "### verifica (pausa sumiu?)"
run uv run --directory "$E" python helpers/verify_cut.py "$EDIT/edl.json" "$EDIT/cut.mp4" --report-only
echo "### re-transcreve o corte novo + align"
run uv run --directory "$E" python helpers/transcribe.py "$EDIT/cut.mp4" --edit-dir "$EDIT" --language auto --force --prompt "Cury, Cidade Villa Lobos, Jaguaré, Parque Villa-Lobos, decorado"
run uv run --directory "$E" python helpers/align_words.py "$EDIT"
echo "### gera captions.json"
run uv run --directory "$E" python helpers/captions.py --edit-dir "$EDIT" --from cut --max-words 3 -o "$EDIT/captions.json"
echo "### fim do texto das legendas (ultimas frases):"
python3 -c "import json;d=json.load(open('$EDIT/transcripts/cut.json'));segs=d.get('segments',[]);[print(round(s['start'],1),s['text'].strip()) for s in segs[-5:]]" 2>&1
echo "===== FIM ====="
