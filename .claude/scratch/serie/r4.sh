export PATH="$HOME/.local/bin:$PATH"; R="$HOME/Downloads/editonny/2026-11-06-serie"
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie
python3 swap.py && python3 gen4.py
J=$R/v4; cp se4.html $J/project/compositions/scenes/se4.html; cd $J/project
python3 -c "
import json;d=json.load(open('project.json'));d['sounds']=json.load(open('/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch/serie/se4.sfx.json'));json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -iE "error|ok:"
python3 build.py hf render --quality standard --output renders/s4c.mp4 2>&1 | grep -iE "^error" | tail -2
ffmpeg -y -i renders/s4c.mp4 -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart /mnt/c/Users/Felipe/Downloads/Atmosfera-4-Banco12Aqui4-v3.mp4 2>/dev/null
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/2596ccd7-cd29-419e-ac2c-ebca31b7a9d1/scratchpad
for s in 6 18 24 44 48 52; do ffmpeg -y -ss $s -i renders/s4c.mp4 -frames:v 1 -vf scale=300:-1 $O/k2_$s.jpg 2>/dev/null; done
ffmpeg -y -i $O/k2_6.jpg -i $O/k2_18.jpg -i $O/k2_24.jpg -i $O/k2_44.jpg -i $O/k2_48.jpg -i $O/k2_52.jpg -filter_complex hstack=6 $O/k2_all.jpg 2>/dev/null; echo fim
