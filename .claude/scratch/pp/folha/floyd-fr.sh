J=~/Downloads/editonny/2026-11-12-floyd-jaguare; O=/mnt/c/Users/Felipe/Desktop/TUDO\ DE\ IA/Editony\ --\ editor\ de\ vídeos/.claude/scratch/pp/folha/floyd
mkdir -p "$O"
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
g(){ ffmpeg -v error -y -ss $2 -i $J/bruto/$1.mov -frames:v 1 -vf "$TM,scale=1080:-2" -q:v 3 "$O/$3.jpg" || ffmpeg -v error -y -ss $2 -i $J/bruto/$1.mov -frames:v 1 -vf "scale=1080:-2" -q:v 3 "$O/$3.jpg"; }
g IMG_9395 4 rosto
g IMG_9398 6 rosto2
g IMG_9389 12 quarto
g IMG_9389 21 cozinha
g IMG_9399 1 maquete
ls -la "$O"
