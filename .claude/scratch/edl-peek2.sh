#!/bin/bash
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
python3 - "$EDIT/edl.json" <<'PY'
import json, sys, pprint
d = json.load(open(sys.argv[1]))
rg = d["ranges"]
print("N ranges:", len(rg))
print("keys[0]:", list(rg[0].keys()))
for i, x in enumerate(rg):
    # print compact
    print(i, {k: x[k] for k in x if k in ("id","source","start","end","in","out","src","t0","t1")})
PY
