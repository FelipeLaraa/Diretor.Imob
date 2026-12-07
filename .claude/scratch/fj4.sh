J=~/Downloads/editonny/2026-11-09-erros
ls $J/edit | head -30
python3 - <<PY
import json,glob
f=glob.glob('$J/edit/captions.json')+glob.glob('$J/edit/*words*.json')
print(f)
c=json.load(open('$J/edit/captions.json'))
for x in c['cues']: print(round(x['start'],2),x['text'])
PY
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad
ffmpeg -y -ss 12 -i $J/project/renders/erros.mp4 -frames:v 1 -vf scale=360:-1 $SP/e12.jpg 2>/dev/null
