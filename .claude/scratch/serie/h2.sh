export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie); T=/tmp/h2; rm -rf $T; mkdir -p $T
tr -d "\r" < "$S/hand.py" > $T/hand.py; tr -d "\r" < "$S/hand2.py" > $T/hand2.py; tr -d "\r" < "$S/folha.py" > $T/folha.py
PY=~/.face-blur/bin/python
$PY -I $T/folha.py "$S/fonts" || exit 1
$PY -I $T/hand2.py $T
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/a72cb0ac-3ac2-4ec2-bf25-7cf0af808a8c/scratchpad; mkdir -p $SP
ffmpeg -y -v error -i /mnt/c/Users/Felipe/Downloads/Atmosfera-Como-Gravar.mp4 -vf "fps=1/3,scale=200:-1,tile=8x2" -frames:v 1 $SP/cg.jpg
ls -la /mnt/c/Users/Felipe/Downloads/Atmosfera-Como-Gravar.mp4 /mnt/c/Users/Felipe/Downloads/Atmosfera-Folha-de-Gravacao.*
