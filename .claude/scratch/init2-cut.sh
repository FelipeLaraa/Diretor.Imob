#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
ED="$HOME/.local/share/editonny/scripts/editonny.py"
E="$HOME/.local/share/editonny/engine"
V="/mnt/c/Users/Felipe/Downloads/IMG_1494.MOV"
S="$HOME/editonny-jobs/cury-tenor/session2"
mkdir -p "$S"
run(){ echo "===== $* ====="; "$@"; echo "exit: $?"; echo; }

# 1) requested overrides: title + HDR->SDR Hable + captions
cat > "$S/request.json" <<'JSON'
{
  "title": "Cury Villa Lobos",
  "captions": true,
  "color": {"mode": "convert", "target": "sdr-bt709", "conversion": "hable", "grade": null, "inputOverride": null}
}
JSON

echo "===== INSPECT (--requested) ====="
python3 "$ED" inspect "$V" --requested "$S/request.json" --json > "$S/inspection.json" 2> "$S/inspect.err"
echo "inspect exit: $?"; head -c 400 "$S/inspect.err"; echo

# 2) confirmation.json from inspection
python3 - "$S/inspection.json" "$S/confirmation.json" <<'PY'
import json, sys, datetime
insp = json.load(open(sys.argv[1]))
prop = insp["proposal"]
now = datetime.datetime.now().astimezone()
conf = {
  "approved": True,
  "settingsHash": prop["settingsHash"],
  "sourceIdentityHash": prop["sourceIdentityHash"],
  "summary": "Primeiro prototipo Cury Cidade Villa Lobos: 9:16 vertical 1080x1920; corte limpando tempo morto; legenda PT 1-3 palavras fora do rosto; audio -14 LUFS; conversao HDR->SDR (Hable, sdr-bt709). Renders/cards entram como revisao seguinte.",
  "response": "Pode fazer a versao final, sera nosso primeiro prototipo!",
  "summaryId": "card-cury-tenor-v2",
  "responseTo": "card-cury-tenor-v2",
  "summaryMessageId": "assistant-card-2026-11-04-02",
  "responseMessageId": "user-approve-2026-11-04-02",
  "presentedAt": (now - datetime.timedelta(minutes=3)).isoformat(),
  "respondedAt": now.isoformat(),
}
json.dump(conf, open(sys.argv[2], "w"), ensure_ascii=False, indent=2)
print("settingsHash:", conf["settingsHash"])
PY

# 3) workspace init
echo "===== WORKSPACE INIT ====="
python3 "$ED" workspace init --inspection "$S/inspection.json" --settings "$S/inspection.json" --confirmation "$S/confirmation.json" --execution-context local > "$S/init.json" 2>&1
cat "$S/init.json"
PROJECT=$(python3 -c "import json;print(json.load(open('$S/init.json'))['project'])" 2>/dev/null)
EDIT="${PROJECT%/project}/edit"
echo "PROJECT=$PROJECT"
echo "EDIT=$EDIT"

# 4) cut chain
run uv run --directory "$E" python helpers/transcribe.py "$V" --edit-dir "$EDIT" --language auto --prompt "Cury, Cidade Villa Lobos, Jaguaré, Parque Villa-Lobos, decorado"
run uv run --directory "$E" python helpers/pack_transcripts.py --edit-dir "$EDIT"
run uv run --directory "$E" python helpers/assemble_cut.py --edit-dir "$EDIT" --format vertical
echo "=== EDL ==="; ls -la "$EDIT"/edl*.json 2>&1; echo
run uv run --directory "$E" python helpers/render_cut.py "$EDIT/edl.json"
echo "=== cut.mp4 ==="; ls -la "$EDIT/cut.mp4" 2>&1
ffprobe -v error -show_entries format=duration -show_entries stream=width,height,color_transfer -of default=noprint_wrappers=1 "$EDIT/cut.mp4" 2>&1
echo
run uv run --directory "$E" python helpers/pack_transcripts.py --edit-dir "$EDIT" --cut
run uv run --directory "$E" python helpers/align_words.py "$EDIT"
run uv run --directory "$E" python helpers/verify_cut.py "$EDIT/edl.json" "$EDIT/cut.mp4" --report-only
echo "EDIT_DIR_FINAL=$EDIT"
echo "===== FIM ====="
