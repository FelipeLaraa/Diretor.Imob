J=$HOME/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor
P0=$HOME/Downloads/editonny/2026-11-09-juros-corretor/project
rm -rf $J/project; cp -r $P0 $J/project; rm -rf $J/project/renders/* $J/project/compositions/scenes/*.html $J/project/assets/cut.mp4
cd $J/project/assets/fonts
B=https://github.com/google/fonts/raw/main/ofl/fraunces
curl -sL -o Fraunces.ttf "$B/Fraunces%5BSOFT%2CWONK%2Copsz%2Cwght%5D.ttf"
curl -sL -o Fraunces-Italic.ttf "$B/Fraunces-Italic%5BSOFT%2CWONK%2Copsz%2Cwght%5D.ttf"
curl -sL -o OFL-Fraunces.txt "$B/OFL.txt"
ls -la; file Fraunces*.ttf
ffmpeg -y -v error -i $HOME/Downloads/editonny/marcas/parque-das-perdizes/site/p3.jpg -vf "crop=725:565:170:295" -q:v 2 $J/project/assets/planta.jpg
ls $J/project/assets
