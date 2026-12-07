export PATH="$HOME/.local/bin:$PATH"
B="$HOME/Downloads/editonny/2026-11-06-atmosfera"; E="$HOME/.local/share/editonny/engine"
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; tr -d "\r" < cut3.py > /tmp/cut3.py; python3 /tmp/cut3.py
ffprobe -v error -show_entries format=duration -of csv=p=0 $B/edit/cut.mp4
uv run --directory $E python helpers/transcribe.py $B/edit/cut.mp4 --edit-dir $B/edit --language pt --no-prompt --force 2>&1 | tail -1
uv run --directory $E python helpers/align_words.py $B/edit >/dev/null 2>&1
uv run --directory $E python helpers/captions.py --edit-dir $B/edit --from cut --max-words 3 2>&1 | tail -1
python3 -c "
import json;json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=60.0,frames=1800,video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=60.0,out_start=0,out_end=60.0)]),open('$B/edit/cut_timeline.json','w'))"
rm -rf $B/project; cp -r $HOME/Downloads/editonny/2026-11-05-teste-rapido/project2 $B/project; rm -rf $B/project/renders/* $B/project/compositions/scenes/v2fx.html
cd $B/project
python3 -c "
import json;d=json.load(open('project.json'));d['title']='Atmosfera Jaguare II';d['edit']='../edit';d['corrections']={}
d['scenes']=[];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 - <<'P'
import json,glob
p=glob.glob('/home/felipe/Downloads/editonny/2026-11-06-atmosfera/edit/transcripts/*.json')
print(p)
for f in p:
  d=json.load(open(f)); w=d.get('words') or [x for s in d.get('segments',[]) for x in s.get('words',[])]
  print(' '.join(x.get('word',x.get('text','')).strip() for x in w))
P
