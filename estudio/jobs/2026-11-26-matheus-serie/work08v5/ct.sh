#!/bin/bash
cd ~/Downloads/editonny/2026-11-26-matheus-serie/work08v5
mkdir -p ct; rm -f ct/*.png
python3 - <<'PY'
import json
V=json.load(open("vtimes.json"))
print(" ".join(str(round(s+d/2,2)) for s,d in zip(V["starts"],V["durs"])))
PY
for t in $(python3 -c "
import json
V=json.load(open('vtimes.json'))
print(' '.join(str(round(s+d/2,2)) for s,d in zip(V['starts'],V['durs'][:-1]+[0.9])))"); do
  ffmpeg -y -v error -ss $t -i out08.mp4 -frames:v 1 -vf scale=270:480 ct/$(printf %06.2f $t).png < /dev/null
done
ffmpeg -y -v error -pattern_type glob -i 'ct/*.png' -vf tile=7x2 -frames:v 1 -q:v 3 ~/Downloads/editonny/2026-11-26-matheus-serie/contact/08.jpg < /dev/null
# 1fps sheet for QA
ffmpeg -y -v error -i out08.mp4 -vf "fps=1,scale=216:384,tile=10x4" -frames:v 1 -q:v 3 qa1fps.jpg < /dev/null
ls -la ~/Downloads/editonny/2026-11-26-matheus-serie/contact/08.jpg qa1fps.jpg
