#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
cd "$P" || exit 1

echo "### edita project.json: fullscreen + fotos polaroid no topo"
python3 - "$P/project.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))

# 1) pessoa em tela cheia o tempo todo (sem contain)
d["blocks"] = [{"scene": "fullscreen", "start": 0}]

# 2) remove polaroids/fotos antigas, mantem os cards de texto/numero
keep_ids = {"a_cury","a_dif","a_preco","a_cond","a_wpp","a_urgencia"}
d["animations"] = [a for a in d["animations"] if a.get("id") in keep_ids]
for a in d["animations"]:
    a["where"] = "top"

# 3) fotos como polaroid no topo, uma por vez
def pola(pid, file, at, exit, cap, focus="50% 45%"):
    return {"type":"polaroid","id":pid,"where":"top","exit":exit,
            "photos":[{"file":"assets/"+file,"at":at,"captions":cap,"focus":focus}]}

fotos = [
    pola("a_planta","planta.png",23.4,26.2,"Planta · 35m²","50% 50%"),
    pola("a_f1","fachada.jpg",26.4,27.4,"Fachada"),
    pola("a_f2","academia.jpg",27.4,28.5,"Academia"),
    pola("a_f3","pet.jpg",28.5,29.6,"Pet care"),
    pola("a_f4","jardim.jpg",29.6,30.9,"Área verde"),
]
# aviso honestidade (render = ilustrativo)
ilustr = {"type":"label","id":"a_ilustr","at":23.4,"exit":30.9,
          "text":"imagens ilustrativas","where":"top","maxWidth":520}

d["animations"] += fotos + [ilustr]
json.dump(d, open(p,"w"), ensure_ascii=False, indent=2)
print("blocks:", len(d["blocks"]), "| animations:", len(d["animations"]))
for a in d["animations"]:
    print("  ", a.get("id"), a.get("type"), a.get("at"), "->", a.get("exit"))
PY

echo "### compose + render draft v6"
python3 build.py compose 2>&1 | tail -4
echo "compose exit: ${PIPESTATUS[0]}"
python3 build.py hf render --quality draft --output renders/cards_v6.mp4 2>&1 | tail -8
ls -la "$P/renders/cards_v6.mp4" 2>&1
echo "===== FIM ====="
