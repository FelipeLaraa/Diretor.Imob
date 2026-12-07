export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd)
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r1
python3 "$S/r1v3_scene.py" || exit 1
cd $J/project
python3 -c "
import json;d=json.load(open('project.json'));d['title']='r1';d['edit']='../edit'
d['captions']['enabled']=False
d['sounds']=json.load(open('$J/sfx.json'))
d['scenes']=[{'file':'compositions/scenes/r1.html','start':0,'end':23.85}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | tail -5
grep -c "caption-cue" index.html
python3 build.py hf lint 2>&1 | tail -8
python3 -c "
import json
for c in json.load(open('$J/legenda-chunks.json')): print(c['show'],c['text'],c['n'])"
