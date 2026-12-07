#!/bin/bash
JOB="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1"
P="$JOB/project/v002/project"
ED="$JOB/project/v002/edit"
echo "=== JOB ==="; echo "$JOB"
echo "=== cut + fontes ==="
ls -la "$ED/cut.mp4" 2>&1
ls -la /mnt/c/Users/Felipe/Downloads/IMG_1494.MOV 2>&1
find "$HOME" -name "IMG_1494_sdr.mp4" 2>/dev/null | head
echo "=== assets ==="
ls "$P/assets"/*.jpg "$P/assets"/*.png 2>&1
echo "=== legenda/transcricao (texto + tempos) ==="
F=$(find "$ED" -name "captions.json" -o -name "cut.json" 2>/dev/null | head -1)
echo "arquivo: $F"
python3 - "$F" <<'PY'
import json,sys
try:
    d=json.load(open(sys.argv[1],encoding="utf-8"))
except Exception as e:
    print("erro:",e); raise SystemExit
segs = d if isinstance(d,list) else d.get("captions") or d.get("segments") or d.get("words") or []
for s in segs:
    a=s.get("start",s.get("at")); t=s.get("text","")
    if a is not None: print(f"{a:6.2f}  {t}")
PY
echo "=== cards atuais (project.json) ==="
python3 - "$P/project.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
print("style:",d.get("style"))
for a in d.get("animations",[]):
    ph=a.get("photos")
    at=ph[0]["at"] if ph else a.get("at")
    print(" ",a.get("id"),a.get("type"),"@",at,"->",a.get("exit"),"|",a.get("text") or a.get("title") or (a.get("label")) or (ph[0].get("captions") if ph else ""))
PY
echo "FIM"
