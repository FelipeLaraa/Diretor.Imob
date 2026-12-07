export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie); cd "$S"
J=$HOME/Downloads/editonny/2026-11-10-preview-final; ES=~/Downloads/editonny/2026-11-10-erros-esfera; DL=/mnt/c/Users/Felipe/Downloads
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
for f in pvscene pvcomp pvseg; do tr -d "\r" < $f.py > /tmp/$f.py; done
cp /tmp/pvseg.py "$S/pvseg_lf.py"
~/.face-blur/bin/python ../story.py || exit 1
if [ -z "$SKIPCOMP" ]; then cp pvcomp.py /tmp/x.py; python3 -c "
import re;s=open('/tmp/pvcomp.py').read().replace('HERE = os.path.dirname(os.path.abspath(__file__))','HERE = \"$S\"');open('/tmp/pvcomp.py','w').write(s)"; python3 /tmp/pvcomp.py || exit 1; fi
tr -d "\r" < pvscene.py > pvscene_lf.py; python3 pvscene_lf.py || exit 1
D=$(python3 -c "import json;print(json.load(open('$J/dur.json'))['dur'])")
cd $J/project; rm -rf renders/* compositions/scenes/*.html; cp "$S/pv.html" compositions/scenes/pv.html
python3 -c "
import json;d=json.load(open('project.json'));d['title']='pv';d['edit']='../edit'
d['sounds']=json.load(open('$S/pv.sfx.json'))
d['scenes']=[{'file':'compositions/scenes/pv.html','start':0,'end':$D}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -iE "error|ok:"
python3 build.py hf render --quality standard --output renders/v.mp4 2>&1 | grep -iE "^error" | tail -2
OU=$(python3 -c "print(round($D-0.97,2))")
ffmpeg -y -v error -i renders/v.mp4 -framerate 24 -itsoffset 6.65 -i $ES/intro/%04d.png -stream_loop 1 -framerate 24 -itsoffset 36.55 -t 9.05 -i $ES/mini2/%04d.png -framerate 24 -itsoffset $OU -i $ES/outro/%04d.png \
 -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass[a];[a][2:v]overlay=40:390:eof_action=pass[b];[b][3:v]overlay=0:0:eof_action=repeat[v]" \
 -map "[v]" -map 0:a -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart -t $D $DL/Atmosfera-Previa-Final.mp4
ffmpeg -y -v error -i $DL/Atmosfera-Previa-Final.mp4 -vf "fps=1,scale=180:-1,tile=11x6" -frames:v 1 $O/pv.jpg
ls -la $DL/Atmosfera-Previa-Final.mp4; echo fim
