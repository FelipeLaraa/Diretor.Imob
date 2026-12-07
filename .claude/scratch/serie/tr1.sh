S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
tr -d "\r" < "$S/trans.py" > /tmp/trans.py
~/.face-blur/bin/python -I /tmp/trans.py || exit 1
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/a72cb0ac-3ac2-4ec2-bf25-7cf0af808a8c/scratchpad
F=/mnt/c/Users/Felipe/Downloads/Atmosfera-Teste-Transicoes.mp4
~/.face-blur/bin/python -I - "$F" "$SP" <<'EOF'
import sys, json, cv2, numpy as np
F, SP = sys.argv[1], sys.argv[2]; C = json.load(open("/tmp/trans_cuts.json"))
cap = cv2.VideoCapture(F); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(cv2.resize(f, (180, 320)))
for k in ("erro2", "crash", "match"):
    c = C[k]; sel = list(range(c - 7, c + 11))
    row = [cv2.putText(fr[i].copy(), str(i - c), (5, 25), 0, .8, (0, 255, 255), 2) for i in sel if 0 <= i < len(fr)]
    cv2.imwrite(f"{SP}/tr_{k}.jpg", np.vstack([np.hstack(row[:9]), np.hstack(row[9:18])]))
EOF
