S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
D=/mnt/c/Users/Felipe/Downloads/Matheus; K=/tmp/mf; mkdir -p $K
g(){ ffmpeg -y -v error -ss $2 -i "$1" -frames:v 1 $K/$3.png; }
g $D/entrega/Matheus-Reel1-Aluguel.mp4 1 reel1
g $D/entrega/Matheus-Reel2-SemCLT.mp4 1 reel2
g $D/entrega/Matheus-Reel3-VillaLobos.mp4 1 reel3
g $D/entrega/Matheus-Reel4-BarraFunda.mp4 1 reel4
tr -d "\r" < "$S/cronopdf.py" > /tmp/cronopdf.py
~/.face-blur/bin/python -I /tmp/cronopdf.py "$S/fonts" $K $D/entrega/estaticos-v2 $D/cronograma-12-dias.png || exit 1
cp /tmp/crono.png /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/69c115df-86f4-43b4-a9ee-a06a9d7f014b/scratchpad/
