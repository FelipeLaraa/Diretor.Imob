cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; tr -d "\r" < cut.py > /tmp/cut.py; python3 /tmp/cut.py | head -c 5; echo
cd ~/Downloads/editonny/2026-11-05-teste-rapido/project
python3 -c "
import json;d=json.load(open('project.json'));d['corrections']={'contos':'conto'};json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
python3 build.py compose 2>&1 | grep -i "error\|ok:"
python3 build.py hf render --quality standard --output renders/teste_v3.mp4 2>&1 | grep -iE "^error" | grep -v numpy | tail -2
V=renders/teste_v3.mp4; ls -la $V
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
ffmpeg -y -i $V -vf "fps=1,scale=216:-1,tile=8x3" -frames:v 1 $O/tc2.jpg 2>/dev/null
ffmpeg -y -ss 3 -i $V -frames:v 1 -vf scale=540:-1 $O/v2_3.jpg 2>/dev/null
ffmpeg -y -i renders/teste_v3.mp4 -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart /mnt/c/Users/Felipe/Downloads/Teste-ImovelNaPlanta-FINAL.mp4 2>/dev/null; ls -la /mnt/c/Users/Felipe/Downloads/Teste-ImovelNaPlanta-FINAL.mp4
