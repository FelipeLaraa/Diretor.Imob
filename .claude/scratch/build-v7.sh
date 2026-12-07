#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
export EDITONNY_ENGINE_DIR="$HOME/.local/share/editonny/engine"
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
cd "$P" || exit 1

python3 - "$P/project.json" <<'PY'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
d["blocks"] = [{"scene": "fullscreen", "start": 0}]
keep = {"a_cury","a_dif","a_preco","a_cond","a_wpp","a_urgencia"}
d["animations"] = [a for a in d["animations"] if a.get("id") in keep]
for a in d["animations"]:
    a["where"] = "top"

def pola(pid, file, at, exit, cap, focus="50% 45%"):
    return {"type":"polaroid","id":pid,"where":"top","exit":exit,
            "photos":[{"file":"assets/"+file,"at":at,"captions":cap,"focus":focus}]}

# fotos ANTES do checklist (tour visual), uma por vez
fotos = [
    pola("a_planta","planta.png",20.9,21.9,"Planta · 35m²","50% 50%"),
    pola("a_f1","fachada.jpg",21.9,23.0,"Fachada"),
    pola("a_f2","academia.jpg",23.0,24.1,"Academia"),
    pola("a_f3","pet.jpg",24.1,25.2,"Pet care"),
    pola("a_f4","jardim.jpg",25.2,26.3,"Área verde"),
]
# aviso de honestidade discreto, embaixo, durante as fotos
ilustr = {"type":"label","id":"a_ilustr","at":20.9,"exit":26.3,
          "text":"imagens ilustrativas","where":"bottom","maxWidth":520}

d["animations"] += fotos + [ilustr]
json.dump(d, open(p,"w"), ensure_ascii=False, indent=2)
print("blocks:",len(d["blocks"]),"animations:",len(d["animations"]))
for a in d["animations"]:
    ph=a.get("photos"); print("  ",a.get("id"),a.get("type"),(ph[0]["at"] if ph else a.get("at")),"->",a.get("exit"))
PY

echo "### compose + render draft v7"
python3 build.py compose 2>&1 | tail -3
python3 build.py hf render --quality draft --output renders/cards_v7.mp4 2>&1 | tail -6
ls -la "$P/renders/cards_v7.mp4" 2>&1
echo "===== FIM ====="
