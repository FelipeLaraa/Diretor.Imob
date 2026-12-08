# usage: mt_t02.sh P HTML t1,t2,...
P=$1; HTML=$2; TS=$3
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
O=~/Downloads/editonny/2026-11-26-matheus-serie; W=$O/work$P
mkdir -p $W/ov $W/test; cp $SP/$HTML $W/ov/ov.html; cp $SP/mt_render.js $W/ov/render.js
cp ~/Downloads/editonny/marcas/matheus/fontes/BarlowCondensed-Bold.ttf $W/ov/; cp ~/Downloads/editonny/marcas/matheus/fontes/Oswald\[wght\].ttf $W/ov/Oswald.ttf
cp $SP/mt_paper.js $W/ov/paper.js; (cd $W/ov && node paper.js $W/ov/paper.png); export PIECE=$P; cd $W/ov; rm -f $W/test/*; node render.js bar 0 0 $W/test; node render.js times $TS 0 $W/test
cd $W/test; n=0
for f in $(ls t_*.png | sort -t_ -k2 -n); do t=${f#t_}; t=${t%.png}; n=$((n+1))
  src=$(python3 -c "print(3.5+$t*0.75)")
  ffmpeg -y -loglevel error -ss $src -i /mnt/c/Users/Felipe/Downloads/Matheus/bruto/decorado.mp4 -i bar.png -i $f -filter_complex "[0:v]scale=1080:1920:flags=lanczos[b];[b][1:v]overlay[c];[c][2:v]overlay,scale=432:768" -frames:v 1 p_$(printf %02d $n).png
done
ffmpeg -y -loglevel error -framerate 1 -i p_%02d.png -vf "tile=${n}x1" -frames:v 1 $SP/prev.png
