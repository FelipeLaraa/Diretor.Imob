export PATH="$HOME/.local/bin:$PATH"
B="$HOME/Downloads/editonny/2026-11-05-teste-rapido"; E="$HOME/.local/share/editonny/engine"
mkdir -p $B/edit2
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; tr -d "\r" < cut2.py > /tmp/cut2.py; python3 /tmp/cut2.py | head -c 3; echo
tr -d "\r" < v2fx.html > /tmp/v2fx.html
uv run --directory $E python helpers/transcribe.py $B/edit2/cut.mp4 --edit-dir $B/edit2 --language pt --no-prompt --force 2>&1 | tail -1
uv run --directory $E python helpers/align_words.py $B/edit2 >/dev/null 2>&1
uv run --directory $E python helpers/captions.py --edit-dir $B/edit2 --from cut --max-words 3 2>&1 | tail -1
python3 -c "
import json;json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=37.75,frames=1133,video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=37.75,out_start=0,out_end=37.75)]),open('$B/edit2/cut_timeline.json','w'))"
rm -rf $B/project2; cp -r $B/project $B/project2; rm -rf $B/project2/renders/*
cp /tmp/v2fx.html $B/project2/compositions/scenes/v2fx.html
cd $B/project2
python3 -c "
import json;d=json.load(open('project.json'));d['edit']='../edit2';d['animations']=[];d['corrections']={'contos':'conto'}
d['scenes']=[{'file':'compositions/scenes/v2fx.html','start':0,'end':37.75}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -iE "error|warn|ok:" | head
