export PATH="$HOME/.local/bin:$PATH"
R="$HOME/Downloads/editonny/2026-11-06-serie"; E="$HOME/.local/share/editonny/engine"; P0="$HOME/Downloads/editonny/2026-11-06-atmosfera/project"
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie
tr -d "\r" < cuts.py > /tmp/cuts.py; python3 /tmp/cuts.py
for n in 1 2 3 4; do J=$R/v$n; D=$(cat $J/dur.txt)
  uv run --directory $E python helpers/transcribe.py $J/edit/cut.mp4 --edit-dir $J/edit --language pt --no-prompt --force 2>&1 | tail -1
  uv run --directory $E python helpers/align_words.py $J/edit >/dev/null 2>&1
  python3 -c "
import json;D=$D;json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=int(D*30),video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$J/edit/cut_timeline.json','w'))"
  rm -rf $J/project; cp -r $P0 $J/project; rm -rf $J/project/renders/* $J/project/compositions/scenes/atm.html
done
for n in 1 2 3 4; do python3 - <<P
import json
w=json.load(open('$R/v$n/edit/transcripts/cut.json'))['words']
print('v$n', ' '.join(f"{x['text']}@{x['start']:.1f}" for x in w))
P
done
