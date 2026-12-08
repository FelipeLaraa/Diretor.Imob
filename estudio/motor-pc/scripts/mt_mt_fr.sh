# usage: mt_fr.sh file t1 t2 ...  -> frs.png (tile)
F=$1; shift
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
rm -rf /tmp/mt_fr; mkdir -p /tmp/mt_fr; n=0
for t in "$@"; do n=$((n+1)); ffmpeg -y -loglevel error -ss $t -i $F -frames:v 1 -vf scale=432:768 /tmp/mt_fr/f$(printf %02d $n).png; done
ffmpeg -y -loglevel error -framerate 1 -i /tmp/mt_fr/f%02d.png -vf "tile=${n}x1" -frames:v 1 $SP/frs.png
