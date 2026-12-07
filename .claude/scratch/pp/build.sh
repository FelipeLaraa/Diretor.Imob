export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/pp)
J=$HOME/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor
python3 "$S/pscene.py" || exit 1
cd $J/project
python3 -c "
import json;d=json.load(open('project.json'));d['title']='pp';d['edit']='../edit'
d['captions']['enabled']=False
d['sounds']=json.load(open('$J/sfx.json'))
d['scenes']=[{'file':'compositions/scenes/pp.html','start':0,'end':41.4}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | tail -5
grep -c "caption-cue" index.html
