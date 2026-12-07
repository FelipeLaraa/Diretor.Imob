export PATH="$HOME/.local/bin:$PATH"; E="$HOME/.local/share/editonny/engine"
J=$HOME/Downloads/editonny/2026-11-09-juros-corretor
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
cd "$S"; tr -d "\r" < jcomp2.py > /tmp/jcomp2.py; python3 /tmp/jcomp2.py
tr -d "\r" < ju2.py > ju2_lf.py; python3 ju2_lf.py
D=$(python3 -c "import json;print(json.load(open('$J/dur.json'))['dur'])")
cd $J/project
cp "$S"/fonts/*.ttf assets/fonts/
sed -i 's/defaultCaptionY=1290/defaultCaptionY=1420/; s/captions=(1100, 1400), alternateCaptions=(1420, 1120)/captions=(1380, 1440), alternateCaptions=(1420, 1400)/' build.py
grep -c "defaultCaptionY=1420" build.py
cp "$S/ju2.html" compositions/scenes/ju2.html; rm -f compositions/scenes/ju.html
python3 -c "
import json;d=json.load(open('project.json'))
d['sounds']=json.load(open('$S/ju2.sfx.json'))
d['scenes']=[{'file':'compositions/scenes/ju2.html','start':0,'end':$D}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -iE "error|ok:|stale"
python3 build.py hf render --quality standard --output renders/ju2.mp4 2>&1 | grep -iE "^error|stale" | tail -3
ffmpeg -y -i renders/ju2.mp4 -c:v libx264 -crf 26 -preset medium -c:a copy -movflags +faststart /mnt/c/Users/Felipe/Downloads/Atmosfera-Juros-Corretor-v2.mp4 2>/dev/null
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
ffmpeg -y -i renders/ju2.mp4 -vf "fps=1,scale=180:-1,tile=10x7" -frames:v 1 $O/ju2.jpg 2>/dev/null; echo fim
