#!/bin/bash
E="$HOME/.local/share/editonny/engine"
JOB="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
TPL="$E/project-template"

echo "=== 1) baixa Anton.ttf ==="
for FD in "$TPL/assets/fonts" "$JOB/assets/fonts"; do
  if [ -d "$FD" ]; then
    if [ ! -f "$FD/Anton.ttf" ]; then
      curl -fsSL -o "$FD/Anton.ttf" "https://github.com/google/fonts/raw/main/ofl/anton/Anton-Regular.ttf"
    fi
    echo "$FD/Anton.ttf: $(wc -c < "$FD/Anton.ttf" 2>/dev/null) bytes"
  fi
done

echo "=== 2) patch build.py (STYLES dinamico + Anton font + caption) ==="
python3 - "$TPL/build.py" "$JOB/build.py" <<'PY'
import sys
DIN = ("'dinamico': dict(paper='#fffdf9', line='#f0e2d6', base='#ffd0ab', accent='#e85d1a', "
  "ink='#14314e', green='#2e9e5b', red='#e5484d', captionOutline='#12243a', backgroundText='#14314e', "
  "button='#e85d1a', shadow='0 12px 0 -2px #ffd0ab, 0 22px 44px rgba(20,49,78,.30), inset 0 -8px 0 rgba(255,208,171,.35)', "
  "border='0 0 0 6px #ffd0ab, 0 16px 0 2px #e85d1a, 0 30px 50px rgba(20,49,78,.30)', "
  "background='background-color:#fffdf9;background-image:linear-gradient(#f0e2d6 2px,transparent 2px),"
  "linear-gradient(90deg,#f0e2d6 2px,transparent 2px);background-size:60px 60px', "
  "onAccent='#ffffff', onBase='#14314e', onGreen='#ffffff', onRed='#ffffff', stampBackground='rgba(255,253,249,.94)', "
  "phoneRim='#fffdf9', phoneBody='#14314e', item='#ffffff', polaroid='#fffdf9', hudBackground='rgba(11,8,25,.88)', "
  "hudBorder='#49445d', hud_n='#ffd0ab', hud_tc='#b9b5c7', behindText='#fffdf9', highlight='#ff7a1a', "
  "sceneUsesStyleBackground=False)")
for p in sys.argv[1:]:
    t = open(p, encoding='utf-8').read(); orig = t
    # a) STYLES: insere dinamico antes do fecho (ancora = fim do amber)
    if "'dinamico':" not in t:
        t = t.replace("sceneUsesStyleBackground=True)}", "sceneUsesStyleBackground=True), " + DIN + "}", 1)
    # b) Anton @font-face dentro de FONTS_CSS (antes do Caveat)
    if "font-family:Anton" not in t:
        t = t.replace('@font-face{font-family:Caveat;src:url("assets/fonts/Caveat.ttf")',
                      '@font-face{font-family:Anton;src:url("assets/fonts/Anton.ttf") format("truetype");font-weight:400;font-display:block}\\n@font-face{font-family:Caveat;src:url("assets/fonts/Caveat.ttf")', 1)
        # c) legenda usa Anton (nos dois estilos de caption)
        t = t.replace("white-space:nowrap;font-weight:900;color:#ffffff;",
                      "white-space:nowrap;font-family:Anton;font-weight:900;color:#ffffff;")
        t = t.replace("white-space:nowrap;opacity:0;z-index:50}\\n.cap span{display:inline-block;font-weight:700;",
                      "white-space:nowrap;opacity:0;z-index:50}\\n.cap span{display:inline-block;font-family:Anton;font-weight:700;")
    if t != orig:
        open(p,'w',encoding='utf-8').write(t); print("PATCHED", p)
    else:
        print("sem mudanca (ja aplicado?)", p)
PY

echo "=== 3) verifica ==="
for p in "$TPL/build.py" "$JOB/build.py"; do
  echo "-- $p"
  grep -c "'dinamico':" "$p"
  grep -c "font-family:Anton" "$p"
done
echo "FIM-LOCK"
