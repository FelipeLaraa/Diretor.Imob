#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/project"
EDIT="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v001/edit"
IMG="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/40d5ef81-5da1-470c-bdcc-93eb5c1d6275/images"

echo "### copia planta pra assets/"
cp "$IMG/1.png" "$P/assets/planta.png" && echo "planta ok"

echo "### edita project.json (animations)"
python3 - "$P/project.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
d["animations"] = [
  {"type":"label","id":"a_cury","at":10.1,"exit":15.4,"text":"*Cury* · +30 lançamentos"},
  {"type":"polaroid","id":"a_planta","photos":[{"file":"assets/planta.png","at":22.0}]},
  {"type":"checklist","id":"a_dif","title":"No condomínio","items":[
     {"text":"Piscina","at":26.4},{"text":"Academia","at":27.4},
     {"text":"Pet care","at":28.5},{"text":"Churrasqueira","at":29.6}]},
  {"type":"counter","id":"a_preco","at":32.0,"exit":35.2,"finalValue":255000,"prefix":"R$ ","label":"a partir de","duration":1.2},
  {"type":"checklist","id":"a_cond","title":"Só até *20/12*","items":[
     {"text":"Desconto","at":36.4},{"text":"Entrada facilitada","at":38.9},
     {"text":"Taxa mais baixa","at":40.6}]},
  {"type":"label","id":"a_wpp","at":54.8,"text":"*WhatsApp* 11 98780-4440"}
]
json.dump(d, open(p,"w"), ensure_ascii=False, indent=2)
print("animations:", len(d["animations"]))
PY

echo "### tira 'Obrigado' da legenda"
python3 - "$EDIT/captions.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
def txt(c): return (c.get("text") or " ".join(w.get("text","") for w in c.get("words",[]))) if isinstance(c,dict) else str(c)
if isinstance(d, list): cues=d; put=lambda n: n
elif isinstance(d, dict):
    for k in ("captions","cues","items","lines"):
        if isinstance(d.get(k), list): cues=d[k]; key=k; break
    else: cues=[]
else: cues=[]
before=len(cues)
kept=[c for c in cues if "obrigado" not in txt(c).strip().lower()]
removed=before-len(kept)
if isinstance(d, list): json.dump(kept, open(p,"w"), ensure_ascii=False, indent=2)
else: d[key]=kept; json.dump(d, open(p,"w"), ensure_ascii=False, indent=2)
print("legendas: antes",before,"depois",len(kept),"removidas",removed)
PY

echo "### compose + render"
cd "$P" || exit 1
python3 build.py compose 2>&1 | tail -4
echo "compose exit: ${PIPESTATUS[0]}"
python3 build.py hf render --quality draft --output renders/cards_draft.mp4 2>&1 | tail -8
echo "render exit (ignora se mp4 existir): ${PIPESTATUS[0]}"
ls -la "$P/renders/cards_draft.mp4" 2>&1
ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,width,height -of default=noprint_wrappers=1 "$P/renders/cards_draft.mp4" 2>&1
echo "===== FIM ====="
