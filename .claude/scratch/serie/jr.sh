export PATH="$HOME/.local/bin:$PATH"; E="$HOME/.local/share/editonny/engine"
J=$HOME/Downloads/editonny/2026-11-09-juros-corretor
S=/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie
cd $S; tr -d "\r" < ju.py > /tmp/ju.py; cp /tmp/ju.py ju_lf.py; python3 ju_lf.py
D=$(python3 -c "import json;print(json.load(open('$J/dur.json'))['dur'])")
uv run --directory $E python helpers/transcribe.py $J/edit/cut.mp4 --edit-dir $J/edit --language pt --no-prompt --force 2>&1 | tail -1
uv run --directory $E python helpers/align_words.py $J/edit >/dev/null 2>&1
python3 - <<P
import json
f='$J/edit/transcripts/cut.json'; d=json.load(open(f)); W=d['words']
for w in W:
    t=w['text']
    if t in ('AP','AP?'): w['text']=t.replace('AP','APÊ')
    if t.lower().startswith('atmosfera'): w['text']=t.upper()
json.dump(d,open(f,'w'),ensure_ascii=False); print(' '.join(w['text'] for w in W)[:400])
P
uv run --directory $E python helpers/captions.py --edit-dir $J/edit --from cut --max-words 3 2>&1 | tail -1
python3 -c "
import json;D=$D;json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=int(D*30),video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$J/edit/cut_timeline.json','w'))"
rm -rf $J/project; cp -r $HOME/Downloads/editonny/2026-11-06-serie/v4/project $J/project; rm -rf $J/project/renders/* $J/project/compositions/scenes/se4.html
cp $S/ju.html $J/project/compositions/scenes/ju.html
cd $J/project
python3 -c "
import json;d=json.load(open('project.json'));d['title']='Juros corretor';d['edit']='../edit'
d['sounds']=json.load(open('$(ls -d $S)/ju.sfx.json'))
d['scenes']=[{'file':'compositions/scenes/ju.html','start':0,'end':$D}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -iE "error|ok:"
python3 build.py hf render --quality standard --output renders/ju.mp4 2>&1 | grep -iE "^error" | tail -2
ffmpeg -y -i renders/ju.mp4 -c:v libx264 -crf 26 -preset medium -c:a copy -movflags +faststart /mnt/c/Users/Felipe/Downloads/Atmosfera-Juros-Corretor-FormatoD.mp4 2>/dev/null
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b23a4e0b-298e-40b0-b004-e5165f2f1e25/scratchpad
ffmpeg -y -i renders/ju.mp4 -vf "fps=1,scale=180:-1,tile=10x7" -frames:v 1 $O/ju.jpg 2>/dev/null; echo fim
