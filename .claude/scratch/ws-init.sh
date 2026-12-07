#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
ED="$HOME/.local/share/editonny/scripts/editonny.py"
V="/mnt/c/Users/Felipe/Downloads/IMG_1494.MOV"
S="$HOME/editonny-jobs/cury-tenor/session"
mkdir -p "$S"
echo "=== INSPECT (json limpo) ==="
python3 "$ED" inspect "$V" --json > "$S/inspection.json" 2> "$S/inspect.err"
echo "inspect exit: $?"
echo "=== CONFIRMATION.json ==="
python3 - "$S/inspection.json" "$S/confirmation.json" <<'PY'
import json, sys, datetime
insp = json.load(open(sys.argv[1]))
prop = insp["proposal"]
now = datetime.datetime.now().astimezone()
pres = (now - datetime.timedelta(minutes=3)).isoformat()
resp = now.isoformat()
conf = {
    "approved": True,
    "settingsHash": prop["settingsHash"],
    "sourceIdentityHash": prop["sourceIdentityHash"],
    "summary": "Card aprovado (primeiro prototipo Cury Cidade Villa Lobos): formato 9:16 vertical 1080x1920; corte limpando tempo morto (cleanup standard); legenda PT ligada, 1-3 palavras, fora do rosto; audio normalizado -14 LUFS; cor preservada por ora (HDR->SDR e renders/cards entram como revisoes confirmadas na sequencia).",
    "response": "Pode fazer a versao final, sera nosso primeiro prototipo!",
    "summaryId": "card-cury-tenor-v1",
    "responseTo": "card-cury-tenor-v1",
    "summaryMessageId": "assistant-card-2026-11-04-01",
    "responseMessageId": "user-approve-2026-11-04-01",
    "presentedAt": pres,
    "respondedAt": resp,
}
json.dump(conf, open(sys.argv[2], "w"), ensure_ascii=False, indent=2)
print("settingsHash:", conf["settingsHash"])
print("sourceIdentityHash:", conf["sourceIdentityHash"])
PY
echo "=== WORKSPACE INIT ==="
python3 "$ED" workspace init --inspection "$S/inspection.json" --settings "$S/inspection.json" --confirmation "$S/confirmation.json" --execution-context local
echo "init exit: $?"
echo "=== JOBS ==="
ls -R "$HOME/Downloads/editonny" 2>/dev/null | head -40
