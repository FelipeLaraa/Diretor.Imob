cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie
tr -d "\r" < jcompst.py > jst_lf.py; sed -i 's|/pl.py"|/pl_lf.py"|' jst_lf.py; tr -d "\r" < pl.py > pl_lf.py
~/.face-blur/bin/python ../story.py
T=/tmp/tst; rm -rf $T; mkdir -p $T; cp -r ~/Downloads/editonny/2026-11-09-umdia/edit ~/Downloads/editonny/2026-11-09-umdia/dur.json $T/
JOB=$T FACE="140 340 600" python3 jst_lf.py umdia
ffmpeg -v error -y -ss 12 -i $T/edit/cut.mp4 -frames:v 1 -vf "crop=400:560:0:820" /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad/clean.jpg
