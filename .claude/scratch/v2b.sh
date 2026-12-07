B="$HOME/Downloads/editonny/2026-11-05-teste-rapido"
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; tr -d "\r" < v2fx.html > $B/project2/compositions/scenes/v2fx.html
cd $B/project2
python3 build.py compose 2>&1 | grep -iE "error|warn|ok:" | head
python3 build.py hf lint 2>&1 | tail -5
SECONDS=0
python3 build.py hf render --quality standard --output renders/v2.mp4 2>&1 | grep -iE "^error|warn" | grep -v numpy | tail -4
echo "render=${SECONDS}s"; ls -la renders/v2.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
ffmpeg -y -i renders/v2.mp4 -vf "fps=1,scale=180:-1,tile=10x4" -frames:v 1 $O/v2c.jpg 2>/dev/null
