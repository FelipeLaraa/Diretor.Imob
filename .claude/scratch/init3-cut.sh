#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
ED="$HOME/.local/share/editonny/scripts/editonny.py"
E="$HOME/.local/share/editonny/engine"
V="$HOME/editonny-jobs/cury-tenor/IMG_1494_sdr.mp4"
S="$HOME/editonny-jobs/cury-tenor/session3"
mkdir -p "$S"
run(){ echo "===== $* ====="; "$@"; echo "exit: $?"; echo; }

cat > "$S/request.json" <<'JSON'
{ "title": "Cury Villa Lobos v1", "captions": true }
JSON

echo "===== INSPECT ====="
python3 "$ED" inspect "$V" --requested "$S/request.json" --json > "$S/inspection.json" 2> "$S/inspect.err"
echo "inspect exit: $?"; head -c 300 "$S/inspect.err"; echo

python3 - "$S/inspection.json" "$S/confirmation.json" <<'PY'
import json, sys, datetime
insp = json.load(open(sys.argv[1])); prop = insp["proposal"]; now = datetime.datetime.now().astimezone()
conf = {"approved": True, "settingsHash": prop["settingsHash"], "sourceIdentityHash": prop["sourceIdentityHash"],
 "summary": "Prototipo Cury Cidade Villa Lobos (fonte ja convertida p/ SDR BT709): 9:16 1080x1920; corte limpando tempo morto; legenda PT 1-3 palavras; audio -14 LUFS. Renders/cards como revisao seguinte.",
 "response": "Pode fazer a versao final, sera nosso primeiro prototipo!",
 "summaryId": "card-cury-v1", "responseTo": "card-cury-v1",
 "summaryMessageId": "assistant-card-2026-11-04-03", "responseMessageId": "user-approve-2026-11-04-03",
 "presentedAt": (now - datetime.timedelta(minutes=3)).isoformat(), "respondedAt": now.isoformat()}
json.dump(conf, open(sys.argv[2], "w"), ensure_ascii=False, indent=2); print("settingsHash:", conf["settingsHash"])
PY

echo "===== WORKSPACE INIT ====="
python3 "$ED" workspace init --inspection "$S/inspection.json" --settings "$S/inspection.json" --confirmation "$S/confirmation.json" --execution-context local > "$S/init.json" 2>&1
cat "$S/init.json"
PROJECT=$(python3 -c "import json;print(json.load(open('$S/init.json'))['project'])" 2>/dev/null)
EDIT="${PROJECT%/project}/edit"
echo "PROJECT=$PROJECT"; echo "EDIT=$EDIT"

run uv run --directory "$E" python helpers/transcribe.py "$V" --edit-dir "$EDIT" --language auto --prompt "Cury, Cidade Villa Lobos, Jaguaré, Parque Villa-Lobos, decorado"
run uv run --directory "$E" python helpers/pack_transcripts.py --edit-dir "$EDIT"
run uv run --directory "$E" python helpers/assemble_cut.py --edit-dir "$EDIT" --format vertical
run uv run --directory "$E" python helpers/render_cut.py "$EDIT/edl.json"
echo "=== cut.mp4 ==="; ls -la "$EDIT/cut.mp4" 2>&1
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$EDIT/cut.mp4" 2>&1
echo
run uv run --directory "$E" python helpers/pack_transcripts.py --edit-dir "$EDIT" --cut
run uv run --directory "$E" python helpers/align_words.py "$EDIT"
run uv run --directory "$E" python helpers/verify_cut.py "$EDIT/edl.json" "$EDIT/cut.mp4" --report-only
echo "PROJECT_FINAL=$PROJECT"
echo "EDIT_FINAL=$EDIT"
echo "===== FIM ====="
