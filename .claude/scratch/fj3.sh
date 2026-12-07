J=~/Downloads/editonny/2026-11-09-erros/project
ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 renders/erros.mp4 2>/dev/null; cd $J; ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 renders/erros.mp4
wc -c compositions/scenes/erros.html; cat compositions/scenes/README.md | head -40
grep -oE "(at|t|start)[:=] ?[0-9]+\.?[0-9]*|data-start=\"[0-9.]+\"|// [^\n]{0,80}" compositions/scenes/erros.html | head -80
python3 -c "import numpy;print('np')" ; ~/.art-kit/bin/python -c "import numpy" 2>&1|tail -1; ~/.face-blur/bin/python -c "import numpy,cv2;print('cv2 ok')"
