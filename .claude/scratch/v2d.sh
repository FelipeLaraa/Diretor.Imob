B="$HOME/Downloads/editonny/2026-11-05-teste-rapido"; cd $B/project2
python3 -c "
import json;d=json.load(open('project.json'));d['corrections'].update({'R\$500,00':'500','R\$350,00':'350'});json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -iE "error|ok:"
python3 build.py hf render --quality standard --output renders/v2c.mp4 2>&1 | grep -iE "^error" | tail -2
ffmpeg -y -i renders/v2c.mp4 -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart /mnt/c/Users/Felipe/Downloads/Teste-ImovelNaPlanta-V2.mp4 2>/dev/null
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
ffmpeg -y -i renders/v2c.mp4 -vf "fps=2,scale=120:-1,tile=19x4" -frames:v 1 $O/v2final.jpg 2>/dev/null
ls -la /mnt/c/Users/Felipe/Downloads/Teste-ImovelNaPlanta-V2.mp4
