S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
D=/mnt/c/Users/Felipe/Downloads; M=~/Downloads/editonny/marcas/atmosfera-jaguare; K=/tmp/kf; mkdir -p $K
g(){ ffmpeg -y -v error -ss $2 -i "$1" -frames:v 1 $K/$3.png; }
g $D/Atmosfera-3Erros-Story-Esfera-v2.mp4 1.5 reel1
g $D/Atmosfera-Aluguel-Parcela-IA.mp4 6 reel2
g $D/Atmosfera-Um-Dia-Story-Esfera.mp4 9 reel3
g $D/Atmosfera-3Erros-Story-Esfera-v2.mp4 0.6 face
ffmpeg -y -v error -ss 22 -i "$D/Video Decorado Atmosfera Jaguaré.mp4" -frames:v 1 -vf "delogo=x=128:y=383:w=226:h=80" $K/deco.png
cp $M/paginas/p22.png $K/planta.png; cp $M/paginas/p04.png $K/mapa.png; cp $M/imagens/p05_x268.png $K/fachada.png; cp $M/paginas/p06.png $K/piscina.png; cp $M/paginas/p05.png $K/capa.png
tr -d "\r" < "$S/kitpdf.py" > /tmp/kitpdf.py
rm -f /tmp/kp*.png; ~/.face-blur/bin/python -I /tmp/kitpdf.py "$S/fonts" $K || exit 1
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/69c115df-86f4-43b4-a9ee-a06a9d7f014b/scratchpad
cp /tmp/kp*.png $SP/
