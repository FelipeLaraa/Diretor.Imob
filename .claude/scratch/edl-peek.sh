#!/bin/bash
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
python3 - "$EDIT/edl.json" <<'PY'
import json, sys, pprint
d = json.load(open(sys.argv[1]))
print("TOP:", list(d.keys()) if isinstance(d, dict) else "list")
iv = d["intervals"] if isinstance(d, dict) and "intervals" in d else d
print("N intervals:", len(iv))
print("keys[0]:", list(iv[0].keys()))
for x in iv[5:9]:
    pprint.pprint(x)
PY
