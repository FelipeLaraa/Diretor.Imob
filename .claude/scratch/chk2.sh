V=~/Downloads/editonny/2026-11-05-teste-rapido/project/renders/teste_v1.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
ffmpeg -y -i $V -vf "fps=1,scale=216:-1,tile=8x3" -frames:v 1 $O/tc.jpg 2>/dev/null
ffmpeg -y -ss 12.3 -i $V -frames:v 1 -vf scale=540:-1 $O/t12.jpg 2>/dev/null
ffmpeg -i $V -af loudnorm=print_format=summary -f null - 2>&1 | grep "Input Integrated"
