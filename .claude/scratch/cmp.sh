V=/mnt/c/Users/Felipe/Downloads/Atmosfera-Comparativo-Bolha-x-Story.mp4
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad
ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 $V
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V)
ffmpeg -y -i $V -vf "fps=24/$(python3 -c "print(round($D/24*24,2))"),scale=-1:300,tile=8x3" -frames:v 1 $SP/cmp_sheet.jpg 2>/dev/null; ls -la $SP/cmp_sheet.jpg
