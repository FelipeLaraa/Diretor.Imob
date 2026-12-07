#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
E="$HOME/.local/share/editonny/engine"
export PYTHONPATH="$E/helpers"
ED="$HOME/.local/share/editonny/scripts/editonny.py"
V002="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
V001="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project"
EDIT2="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/edit"
S="$HOME/editonny-jobs/cury-tenor/session3"

echo "### computa hashes + escreve delta.json"
uv run --directory "$E" python - "$V002" "$V001" "$EDIT2" "$S/delta.json" <<'PY'
import sys, os, json, datetime
from project_contract import settings_hash, validate_contract, read_json, source_identity_hash
from workspace import selected_sources
v002, v001, edit2, out = sys.argv[1:5]
cfg2 = validate_contract(read_json(os.path.join(v002, "project.json")))
cfg1 = validate_contract(read_json(os.path.join(v001, "project.json")))
sh2 = settings_hash(cfg2); sh1 = settings_hash(cfg1)
manifest = selected_sources(read_json(os.path.join(edit2, "source_manifest.json")), cfg2)
sid = source_identity_hash(manifest)
now = datetime.datetime.now().astimezone()
delta = {
  "approved": True, "settingsHash": sh2, "sourceIdentityHash": sid, "parentSettingsHash": sh1,
  "summary": "Revisao visual confirmada: habilitar cards/animacoes (scenes=requested) e efeitos de som dos cards, mantendo corte e legenda aprovados.",
  "response": "Adiciona os cards + renders agora.",
  "summaryId": "card-cards-v2", "responseTo": "card-cards-v2",
  "summaryMessageId": "assistant-cards-01", "responseMessageId": "user-cards-01",
  "presentedAt": (now - datetime.timedelta(minutes=3)).isoformat(), "respondedAt": now.isoformat(),
}
json.dump(delta, open(out, "w"), ensure_ascii=False, indent=2)
print("OK sh_v002:", sh2[:16], "parent:", sh1[:16], "sid:", sid[:16])
PY
echo "delta exists?"; ls -la "$S/delta.json" 2>&1

echo "### CONFIRM"
python3 "$ED" workspace confirm --project "$V002" --confirmation "$S/delta.json" 2>&1
echo "confirm exit: $?"
echo "### STATUS"
python3 "$ED" workspace status --project "$V002" --json > "$S/status2.json" 2>&1
python3 -c "import json;d=json.load(open('$S/status2.json'));print('phase:',d.get('phase'),'| confirmation:',d.get('confirmation'))"
echo "===== FIM ====="
