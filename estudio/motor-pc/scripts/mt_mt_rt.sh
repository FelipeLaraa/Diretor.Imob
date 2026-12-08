W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
mkdir -p $W/ov
cp /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/mt_ov.html $W/ov/ov.html
cp /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/mt_render.js $W/ov/render.js
cp ~/Downloads/editonny/marcas/matheus/fontes/BarlowCondensed-Bold.ttf $W/ov/
cp ~/Downloads/editonny/marcas/matheus/fontes/Oswald\[wght\].ttf $W/ov/Oswald.ttf
cd $W/ov
node render.js times "$1" 0 $W/test
