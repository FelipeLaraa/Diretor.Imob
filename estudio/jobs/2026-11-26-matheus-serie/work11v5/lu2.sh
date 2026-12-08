cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work11v5
PY=~/.local/share/editonny/engine/.venv/bin/python
sed -i 's/^FR=.*//' /dev/null
rm -rf cs; mkdir cs
$PY - <<'PYE' > cs/times.txt
import json;V=json.load(open('vtimes.json'))
print(' '.join(str(round(s+d*0.6,2)) for s,d in zip(V['starts'],V['durs'])))
PYE
i=0; for t in $(cat cs/times.txt); do i=$((i+1)); ffmpeg -y -v error -ss $t -i out11.mp4 -frames:v 1 cs/$(printf %02d $i).png < /dev/null; done
bash mont.sh ../contact/11.jpg 8 270 $(ls cs/*.png | tr '\n' ' ')
ls -la ../contact/11.jpg
