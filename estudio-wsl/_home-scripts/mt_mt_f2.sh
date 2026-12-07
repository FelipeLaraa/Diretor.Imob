W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
cd $W; rm -f $SP/fr_*.png
for t in $@; do ffmpeg -y -loglevel error -ss $t -i v03_nocrop.mp4 -frames:v 1 $SP/fr_$t.png; done
