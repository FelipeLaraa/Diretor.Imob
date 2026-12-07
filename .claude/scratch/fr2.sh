O="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/mockup-juros-v2-frames"
D="/mnt/g/Meu Drive/IA DE EDIÇÃO/ATMOSFERA JAGUARÉ"
ls /mnt/g >/dev/null 2>&1 || echo "sem G no wsl"
B=/mnt/c/Users/Felipe/Downloads/Atmosfera-brutos/UM-DIA.MOV
ffmpeg -loglevel error -y -ss 20 -i $B -frames:v 1 -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=540:-2" -q:v 3 "$O/rosto.jpg"
ffmpeg -loglevel error -y -ss 12 -i "/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/mockup-juros-v2-frames/../.claude/scratch/../../mockup-juros-v2-frames/f38.jpg" -frames:v 1 /dev/null 2>/dev/null
ls "$D" 2>&1 | head -3
