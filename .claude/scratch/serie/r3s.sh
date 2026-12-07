export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
P0=$HOME/Downloads/editonny/2026-11-09-juros-corretor/project
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
cd "$S"; tr -d "\r" < sc3.py > sc3_lf.py; tr -d "\r" < jcompst.py > jst_lf.py
python3 sc3_lf.py erros || exit 1
~/.face-blur/bin/python ../story.py || exit 1
N=erros; OUTN=3-Erros-Story; J=$HOME/Downloads/editonny/2026-11-09-$N
FACE="${FACE:-140 340 600}" python3 jst_lf.py $N
D=$(python3 -c "import json;print(json.load(open('$J/dur.json'))['dur'])")
rm -rf $J/project; cp -r $P0 $J/project; rm -rf $J/project/renders/* $J/project/compositions/scenes/*.html
cp "$S/$N.html" $J/project/compositions/scenes/$N.html
cd $J/project
python3 -c "
import json;d=json.load(open('project.json'));d['title']='$N';d['edit']='../edit'
d['sounds']=json.load(open('$S/$N.sfx.json'))
d['scenes']=[{'file':'compositions/scenes/$N.html','start':0,'end':$D}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -iE "error|ok:"
python3 build.py hf render --quality standard --output renders/$N.mp4 2>&1 | grep -iE "^error" | tail -2
ffmpeg -y -i renders/$N.mp4 -c:v libx264 -crf 26 -preset medium -c:a copy -movflags +faststart /mnt/c/Users/Felipe/Downloads/Atmosfera-$OUTN.mp4 2>/dev/null
ffmpeg -y -v error -ss 20 -i renders/$N.mp4 -frames:v 1 -vf scale=540:-2 $O/st20.jpg
ffmpeg -y -i renders/$N.mp4 -vf "fps=1,scale=180:-1,tile=10x7" -frames:v 1 $O/${N}s.jpg 2>/dev/null
# comparativo lado a lado (bolha x story)
DL=/mnt/c/Users/Felipe/Downloads; F=$HOME/.local/share/editonny/engine/assets/fonts/anton/Anton-Regular.ttf
ffmpeg -y -v error -i $DL/Atmosfera-3-Erros.mp4 -i $DL/Atmosfera-$OUTN.mp4 -filter_complex "[0:v]scale=540:960,drawtext=fontfile=$F:text='BOLHA':fontsize=44:fontcolor=white:borderw=6:bordercolor=black:x=(w-text_w)/2:y=24[l];[1:v]scale=540:960,drawtext=fontfile=$F:text='STORY':fontsize=44:fontcolor=white:borderw=6:bordercolor=black:x=(w-text_w)/2:y=24[r];[l][r]hstack[v]" -map "[v]" -map 0:a -c:v libx264 -crf 23 -preset medium -c:a aac -movflags +faststart $DL/Atmosfera-Comparativo-Bolha-x-Story.mp4
echo done
