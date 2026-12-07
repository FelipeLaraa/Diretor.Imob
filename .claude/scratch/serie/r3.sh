export PATH="$HOME/.local/bin:$PATH"; E="$HOME/.local/share/editonny/engine"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
P0=$HOME/Downloads/editonny/2026-11-09-juros-corretor/project
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
cd "$S"; tr -d "\r" < jcompg.py > /tmp/jcg2.py; tr -d "\r" < sc3.py > sc3_lf.py
python3 sc3_lf.py ${ONLY:-erros umdia surpresas} || exit 1
for pair in ${PAIRS:-"erros:3-Erros" "umdia:Um-Dia" "surpresas:Um-Dia-Entrada"}; do
  N=${pair%%:*}; OUTN=${pair#*:}; J=$HOME/Downloads/editonny/2026-11-09-$N
  if [ -z "$SKIPCOMP" ]; then
    python3 /tmp/jcg2.py $N
    uv run --directory $E python helpers/transcribe.py $J/edit/cut.mp4 --edit-dir $J/edit --language pt --no-prompt --force 2>&1 | tail -1
    uv run --directory $E python helpers/align_words.py $J/edit >/dev/null 2>&1
    python3 - <<P
import json
f='$J/edit/transcripts/cut.json'; d=json.load(open(f)); W=d['words']; out=[]
FIX={'AP':'APÊ','AP,':'APÊ,','AP?':'APÊ?','Unip':'UNIP','NIP,':'UNIP,','Curi.':'Cury.','Vila':'VILLA-LOBOS','Vila-Lobos':'VILLA-LOBOS'}
skip=False
for i,w in enumerate(W):
    t=w['text']
    if t in ('Lobos','Lobos,') and out and out[-1]['text']=='VILLA-LOBOS': out[-1]['end']=w['end']; continue
    if t.lower()=='a' and i+1<len(W) and W[i+1]['text'].lower().startswith('atmosfera'): continue
    if t=='o' and i+1<len(W) and W[i+1]['text']=='NIP,': continue
    w['text']=FIX.get(t,t)
    if w['text'].lower().startswith('atmosfera'): w['text']=w['text'].upper()
    out.append(w)
d['words']=out; json.dump(d,open(f,'w'),ensure_ascii=False)
P
    uv run --directory $E python helpers/captions.py --edit-dir $J/edit --from cut --max-words 3 2>&1 | tail -1
  fi
  D=$(python3 -c "import json;print(json.load(open('$J/dur.json'))['dur'])")
  python3 -c "
import json;D=$D;json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=int(D*30),video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$J/edit/cut_timeline.json','w'))"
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
  ffmpeg -y -i renders/$N.mp4 -vf "fps=1,scale=180:-1,tile=10x7" -frames:v 1 $O/$N.jpg 2>/dev/null
  echo "done $N"; cd "$S"
done
