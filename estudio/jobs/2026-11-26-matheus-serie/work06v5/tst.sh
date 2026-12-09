cd ~/Downloads/editonny/2026-11-26-matheus-serie/work06v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY anchors.py >/dev/null; $PY build.py
export PIECE=06v5
rm -rf test; node ov/render.js times "$1" 0 test
$PY - <<'P'
from PIL import Image
import glob
fs=sorted(glob.glob("test/t_*.png"),key=lambda f:float(f.split("t_")[1][:-4]))
n=len(fs);c=min(n,8);r=(n+c-1)//c
W,H=270,480
im=Image.new("RGB",(c*W,r*H),"white")
for i,f in enumerate(fs): im.paste(Image.open(f).convert("RGB").resize((W,H)),((i%c)*W,(i//c)*H))
im.save("test/sheet.jpg",quality=85)
P
