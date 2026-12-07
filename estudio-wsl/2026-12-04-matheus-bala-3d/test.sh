#!/bin/bash
# usage: test.sh "t1,t2,..." tag
cd /home/felipe/Downloads/editonny/2026-12-04-matheus-bala-3d
rm -rf t/$2; mkdir -p t/$2
time node render.js times "$1" 0 0 t/$2 scene.html 2>&1 | head -30
n=$(ls t/$2/*.jpg | wc -l)
ffmpeg -v error -y -pattern_type glob -i "t/$2/t_*.jpg" -vf "scale=270:-2,tile=8x2" -frames:v 1 -update 1 t/sheet_$2.jpg
