#!/bin/bash
# usage: cmp.sh "t1,t2,.." tag   -> t/cmp_<tag>.jpg (ref em cima, nosso embaixo)
cd /home/felipe/Downloads/editonny/2026-12-04-matheus-bala-3d
R=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/novo/ref.mp4
rm -rf t/$2; mkdir -p t/$2
node render.js times "$1" 0 0 t/$2 scene.html 2>&1 | head -20
i=0; for t in ${1//,/ }; do ffmpeg -v error -y -ss $t -i $R -frames:v 1 -vf "scale=-2:1920,crop=1080:1920,scale=270:480" t/$2/r_$(printf %02d $i).png; 
 ffmpeg -v error -y -i t/$2/t_$(printf %06.2f $t).jpg -vf scale=270:480 t/$2/o_$(printf %02d $i).png; i=$((i+1)); done
ffmpeg -v error -y -framerate 1 -i t/$2/r_%02d.png -vf tile=${i}x1 -frames:v 1 -update 1 t/$2/rrow.png
ffmpeg -v error -y -framerate 1 -i t/$2/o_%02d.png -vf tile=${i}x1 -frames:v 1 -update 1 t/$2/orow.png
ffmpeg -v error -y -i t/$2/rrow.png -i t/$2/orow.png -filter_complex vstack t/cmp_$2.jpg
