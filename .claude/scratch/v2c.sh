B="$HOME/Downloads/editonny/2026-11-05-teste-rapido"
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch
cp $B/edit2/cut.mp4 $B/project2/assets/cut.mp4 2>/dev/null
tr -d "\r" < v2fx.html > $B/project2/compositions/scenes/v2fx.html
cd $B/project2
python3 -c "
import json;d=json.load(open('project.json'));d['corrections']={'contos':'conto','R\$300,00':'300','R\$400,00':'400','R\$1.250,00':'1.250','R\$1.250':'1.250'};json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -iE "error|ok:"
python3 build.py hf render --quality standard --output renders/v2b.mp4 2>&1 | grep -iE "^error|sparse" | tail -2
ffmpeg -y -i renders/v2b.mp4 -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart /mnt/c/Users/Felipe/Downloads/Teste-ImovelNaPlanta-V2.mp4 2>/dev/null
ls -la /mnt/c/Users/Felipe/Downloads/Teste-ImovelNaPlanta-V2.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
for s in 20.5 31 34.8; do ffmpeg -y -ss $s -i renders/v2b.mp4 -frames:v 1 -vf scale=360:-1 $O/w_$s.jpg 2>/dev/null; done
ffmpeg -y -i $O/w_20.5.jpg -i $O/w_31.jpg -i $O/w_34.8.jpg -filter_complex hstack=3 $O/w_all.jpg 2>/dev/null
