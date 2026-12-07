export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd)
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r3v2
s=$(date +%s)
python3 "$S/r3v2_cut.py" || exit 1
echo "cut secs $(( $(date +%s) - s ))"
python3 "$S/r3v2_scene.py" || exit 1
cd $J/project
python3 -c "
import json;d=json.load(open('project.json'));d['title']='r3v2';d['edit']='../edit'
d['captions']['enabled']=False
d['sounds']=json.load(open('$J/sfx.json'))
d['scenes']=[{'file':'compositions/scenes/r3v2.html','start':0,'end':18.13}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | tail -5
python3 build.py hf lint 2>&1 | tail -8
python3 -c "
import json
for c in json.load(open('$J/legenda-chunks.json')): print(c['show'],c['text'],c['n'])"
