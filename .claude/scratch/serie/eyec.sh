D=/tmp/eyec; rm -rf $D; mkdir -p $D; cd $D
A=https://asset.eyecannndy.com/media/clip
get(){ curl -sfL -A "Mozilla/5.0" -o $1.webp "$A/$2" && echo "$1 $(stat -c%s $1.webp)" || echo "$1 FAIL"; }
get match1 2024/03/13/261710364709.webp
get match2 2024/02/28/261709103776.webp
get match3 2024/03/13/261710334724.webp
get crash1 2024/02/28/261709102502.webp
get crash2 2024/05/15/261715813298.webp
get crash3 2024/02/28/261709102810.webp
get speed1 2024/03/21/261711006010.webp
get speed2 2024/03/20/261710976682.webp
get speed3 2024/04/01/261711985395.webp
cat > /tmp/eysheet.py <<'EOF'
import sys, glob, os
from PIL import Image, ImageSequence, ImageDraw
SP = sys.argv[1]
for f in sorted(glob.glob("/tmp/eyec/*.webp")):
    n = os.path.basename(f)[:-5]; im = Image.open(f)
    fr = [(x.copy().convert("RGB"), x.info.get("duration", 40)) for x in ImageSequence.Iterator(im)]
    N = len(fr); ms = sum(d for _, d in fr)
    # diferenca entre frames pra achar o corte
    import numpy as np
    a = [np.asarray(x.resize((64, 36))).astype(int) for x, _ in fr]
    diff = [0] + [int(abs(a[i] - a[i - 1]).mean()) for i in range(1, N)]
    print(n, "frames", N, "dur_ms", ms, "size", im.size, "ms/frame", fr[0][1], "cuts>", [i for i, d in enumerate(diff) if d > 25])
    step = max(1, N // 30); sel = list(range(0, N, step))[:30]
    tw = 300; th = int(tw * im.size[1] / im.size[0]); cols = 6; rows = (len(sel) + cols - 1) // cols
    sh = Image.new("RGB", (cols * tw, rows * th), "black"); d = ImageDraw.Draw(sh)
    for k, i in enumerate(sel):
        x, y = (k % cols) * tw, (k // cols) * th; sh.paste(fr[i][0].resize((tw, th)), (x, y))
        d.rectangle((x, y, x + 70, y + 20), fill="black"); d.text((x + 4, y + 4), f"{i} d{diff[i]}", fill="yellow")
    sh.save(f"{SP}/ey_{n}.jpg", quality=80)
EOF
~/.face-blur/bin/python -I /tmp/eysheet.py /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/a72cb0ac-3ac2-4ec2-bf25-7cf0af808a8c/scratchpad
