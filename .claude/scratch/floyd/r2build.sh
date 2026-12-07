export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r2
python3 ~/scr/floyd/r2scene.py || exit 1
cd $J/project
python3 -c "
import json;d=json.load(open('project.json'));d['title']='fr2';d['edit']='../edit'
d['captions']['enabled']=False
d['sounds']=json.load(open('$J/sfx.json'))
d['scenes']=[{'file':'compositions/scenes/fr2.html','start':0,'end':19.5}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | tail -5
s=$(date +%s)
python3 build.py hf lint 2>&1 | tail -8
python3 build.py hf render --quality standard --output renders/v.mp4 2>&1 | tail -8
echo "render secs: $(( $(date +%s) - s ))"
