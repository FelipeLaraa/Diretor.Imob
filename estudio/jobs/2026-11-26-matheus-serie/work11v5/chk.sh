cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work11v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY anchors.py < /dev/null | head -1
$PY build.py < /dev/null
node ov/render.js chk 0 980 x < /dev/null 2>&1 > chk.out
awk -F' [|] ' '{c[$2]++; if(!($2 in f)) f[$2]=$0; l[$2]=$1} END{for(k in c) print k, c[k], "first:", f[k], "last:", l[k]}' chk.out | sort
