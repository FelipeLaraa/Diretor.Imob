cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work11v5
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY build.py < /dev/null
rm -rf test; node ov/render.js times ${1:-1.2,3.1,4.1,5.6,7.9,9.9,12.8,15.2} 0 test < /dev/null 2>&1 | head
ls test | sort -t_ -k2 -n | sed 's#^#test/#' > /tmp/tl.txt
bash mont.sh m1.jpg 8 270 $(cat /tmp/tl.txt | tr '\n' ' ')
