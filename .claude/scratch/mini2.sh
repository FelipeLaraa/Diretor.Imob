cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch && tr -d "\r" < sphere_v2.py > /tmp/sv2.py && ~/.face-blur/bin/python -I /tmp/sv2.py
O=~/Downloads/editonny/2026-11-10-erros-esfera; B=~/Downloads/editonny/2026-11-10-erros-story-esfera/story-esfera.mp4
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad
ffmpeg -y -ss 3 -i $B -framerate 24 -i $O/mini2/%04d.png -filter_complex "[0:v]trim=start=0:duration=1,setpts=PTS-STARTPTS[a];[a][1:v]overlay=40:390[v]" -map "[v]" -ss 36 -frames:v 1 /dev/null 2>/dev/null
ffmpeg -y -ss 36 -i $B -frames:v 1 /tmp/b36.png 2>/dev/null
ffmpeg -y -i /tmp/b36.png -i $O/mini2/0060.png -filter_complex "[0][1]overlay=40:390,crop=540:400:0:300" $SP/mini2_prev.jpg 2>/dev/null; ls $SP/mini2_prev.jpg
