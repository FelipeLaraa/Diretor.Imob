export PATH="$HOME/.local/bin:$PATH"
O=~/Downloads/editonny/2026-11-10-handdraw; mkdir -p $O
[ -f $O/Caveat.ttf ] || curl -sL -o $O/Caveat.ttf 'https://github.com/google/fonts/raw/main/ofl/caveat/Caveat%5Bwght%5D.ttf'
ls -la $O/Caveat.ttf
PY=~/.face-blur/bin/python
$PY -c "import PIL" 2>/dev/null || { uv pip install --python $PY pillow 2>&1 | tail -1; }
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
tr -d "\r" < "$S/hand.py" > /tmp/hand.py
$PY -I /tmp/hand.py
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
ffmpeg -y -v error -i /mnt/c/Users/Felipe/Downloads/Atmosfera-Roteiro-Handdraw.mp4 -vf "fps=1/6,scale=216:-1,tile=9x3" -frames:v 1 $SP/hand.jpg
