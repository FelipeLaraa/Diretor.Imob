cd ~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor
S=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/0d3ff0cc-8c2b-4bd3-8171-3d586376927b/scratchpad
ffmpeg -y -v error -i edit/cut.mp4 -vf "select='eq(n,742)+eq(n,750)+eq(n,758)+eq(n,770)+eq(n,790)',scale=180:-1,tile=5x1" -vsync 0 -frames:v 1 $S/t_cut.png
ffmpeg -y -v error -i final/Perdizes-Corretor-IA.mp4 -vf "select='eq(n,742)+eq(n,750)+eq(n,758)+eq(n,770)+eq(n,790)',scale=180:-1,tile=5x1" -vsync 0 -frames:v 1 $S/t_out.png
