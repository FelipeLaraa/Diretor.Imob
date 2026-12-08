# usage: mt_t05.sh t1,t2,...  (full-frame overlay only, no bg)
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
O=~/Downloads/editonny/2026-11-26-matheus-serie; W=$O/work07
mkdir -p $W/ov $W/test; cp $SP/mt_ov07.html $W/ov/ov.html; cp $SP/mt_render.js $W/ov/render.js
cp ~/Downloads/editonny/marcas/matheus/fontes/BarlowCondensed-Bold.ttf $W/ov/; cp ~/Downloads/editonny/marcas/matheus/fontes/Oswald\[wght\].ttf $W/ov/Oswald.ttf
cp $SP/mt_paper.js $W/ov/paper.js; (cd $W/ov && node paper.js $W/ov/paper.png)
export PIECE=07; cd $W/ov; rm -f $W/test/*; node render.js times $1 0 $W/test 2>&1 | head
cd $W/test; n=0
for f in $(ls t_*.png | sort -t_ -k2 -n); do n=$((n+1)); ffmpeg -y -loglevel error -i $f -vf scale=432:768 q_$(printf %02d $n).png; done
ffmpeg -y -loglevel error -framerate 1 -i q_%02d.png -vf "tile=${n}x1" -frames:v 1 $SP/prev.png
