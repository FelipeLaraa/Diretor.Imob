#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
ED="$HOME/.local/share/editonny/scripts/editonny.py"
V001="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project"
S="$HOME/editonny-jobs/cury-tenor/session3"
echo '{"workflow":{"visuals":{"scenes":"requested"},"audio":{"effects":true}}}' > "$S/changes.json"
echo "### REVISE"
python3 "$ED" workspace revise --project "$V001" --changes "$S/changes.json" --scope visual --json > "$S/revise.json" 2>&1
echo "revise exit: $?"; cat "$S/revise.json"
V002=$(python3 -c "import json;print(json.load(open('$S/revise.json')).get('project',''))" 2>/dev/null)
echo "V002=$V002"
echo "### STATUS"
python3 "$ED" workspace status --project "$V002" --json > "$S/status.json" 2>&1
echo "status exit: $?"
python3 -c "import json;d=json.load(open('$S/status.json'));print('KEYS:',list(d.keys()));print('settingsHash:',d.get('settingsHash'));print('sourceIdentityHash:',d.get('sourceIdentityHash'));print('parentSettingsHash:',d.get('parentSettingsHash'));print('phase:',d.get('phase'))" 2>&1
