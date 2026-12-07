S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
D=/mnt/c/Users/Felipe/Downloads/Floyd; K=/tmp/ff; mkdir -p $K
g(){ ffmpeg -y -v error -ss $2 -i "$1" -frames:v 1 $K/$3.png; }
g $D/Floyd-Reel1-Principal.mp4 ${T1:-2} reel1
g $D/Floyd-Reel2-Tour.mp4 ${T2:-1} reel2
g $D/Floyd-Reel3-Investidor.mp4 ${T3:-3} reel3
tr -d "\r" < "$S/floydpdf.py" > /tmp/floydpdf.py
rm -f /tmp/fp*.png; ~/.face-blur/bin/python -I /tmp/floydpdf.py "$S/fonts" $K $D/estaticos || exit 1
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/69c115df-86f4-43b4-a9ee-a06a9d7f014b/scratchpad
cp /tmp/fp*.png $SP/
