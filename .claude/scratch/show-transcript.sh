#!/bin/bash
F="$HOME/editonny-jobs/cury-tenor/transcripts/WhatsApp Video 2026-11-04 at 09.29.49.json"
python3 - "$F" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
print("CHAVES:", list(d.keys()) if isinstance(d, dict) else type(d))
segs = d.get("segments") if isinstance(d, dict) else None
if segs:
    for s in segs:
        a = s.get("start", 0); b = s.get("end", 0)
        print(f"[{a:6.2f}-{b:6.2f}] {s.get('text','').strip()}")
else:
    # fallback: maybe word list
    words = d.get("words") if isinstance(d, dict) else d
    txt = " ".join(w.get("text", w.get("word","")) for w in words) if words else str(d)[:2000]
    print(txt)
PY
