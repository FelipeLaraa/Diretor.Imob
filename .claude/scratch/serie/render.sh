export PATH="$HOME/.local/bin:$PATH"
R="$HOME/Downloads/editonny/2026-11-06-serie"; E="$HOME/.local/share/editonny/engine"
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie
tr -d "\r" < gen.py > gen_lf.py; python3 gen_lf.py
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/5158c620-bddb-43a4-b93c-467425d21f1f/scratchpad; mkdir -p $O
NAMES=(x "1-AluguelMaisParcela" "2-SegredoDoApe" "3-TresErros" "4-Banco12Aqui4")
for n in 1 2 3 4; do J=$R/v$n; D=$(cat $J/dur.txt)
  uv run --directory $E python helpers/captions.py --edit-dir $J/edit --from cut --max-words 3 2>&1 | tail -1
  cp se$n.html $J/project/compositions/scenes/se$n.html
  cd $J/project
  python3 -c "
import json;d=json.load(open('project.json'));d['title']='Atmosfera serie $n';d['edit']='../edit'
import os
d['sounds']=json.load(open('/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch/serie/se$n.sfx.json'))
d['scenes']=[{'file':'compositions/scenes/se$n.html','start':0,'end':$D}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
  python3 build.py compose 2>&1 | grep -iE "error|ok:"
  python3 build.py hf render --quality standard --output renders/s$n.mp4 2>&1 | grep -iE "^error" | tail -2
  ffmpeg -y -i renders/s$n.mp4 -vf "fps=1,scale=180:-1,tile=10x6" -frames:v 1 $O/s$n.jpg 2>/dev/null
  ffmpeg -y -i renders/s$n.mp4 -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart "/mnt/c/Users/Felipe/Downloads/Atmosfera-${NAMES[$n]}-v2.mp4" 2>/dev/null
  echo "done v$n"; cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie
done
