export PATH="$HOME/.local/bin:$PATH"; E="$HOME/.local/share/editonny/engine"
J=$HOME/Downloads/editonny/2026-11-10-preview-final
python3 - <<P
import json
f='$J/edit/transcripts/cut.json'; d=json.load(open(f)); W=d['words']
for i,w in enumerate(W):
    if w['text']=='pra' and i+1<len(W) and W[i+1]['text']=='o': w['text']='para'
json.dump(d,open(f,'w'),ensure_ascii=False)
P
uv run --directory $E python helpers/captions.py --edit-dir $J/edit --from cut --max-words 3 2>&1 | tail -1
cd $J/project; SECONDS=0
uv run --directory $E python $J/project/tools/person_cutout.py --edit $J/edit --start 0 --end 64.17 2>&1 | tail -3
echo "t=$SECONDS"; ls -la assets/person.webm
ffmpeg -y -v error -c:v libvpx-vp9 -ss 20 -i assets/person.webm -frames:v 1 -vf "scale=360:-2" /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad/person.png
