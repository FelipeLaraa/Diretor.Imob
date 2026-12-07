cd ~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor
S=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/0d3ff0cc-8c2b-4bd3-8171-3d586376927b/scratchpad
ffmpeg -y -v error -i final/Perdizes-Corretor-IA.mp4 -vf "select='eq(n,375)+eq(n,435)+eq(n,555)+eq(n,615)+eq(n,765)+eq(n,789)',scale=270:-1,tile=6x1" -vsync 0 -frames:v 1 $S/chk6.png
