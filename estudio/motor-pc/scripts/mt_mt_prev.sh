W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
cd $W/ov; node render.js bar 0 0 $W/test
cd $W/test
SRC=/mnt/c/Users/Felipe/Downloads/Matheus/bruto/decorado.mp4
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
args=""; n=0
for f in $(ls t_*.png | sort -t_ -k2 -n); do
  t=${f#t_}; t=${t%.png}
  src=$(python3 -c "print(3.5+$t*1.1)")
  ffmpeg -y -loglevel error -ss $src -i $SRC -i bar.png -i $f -filter_complex "[0:v]scale=1080:1920:flags=lanczos[b];[b][1:v]overlay[c];[c][2:v]overlay,scale=360:640" -frames:v 1 p_$t.png
  n=$((n+1))
done
ffmpeg -y -loglevel error -pattern_type glob -i 'p_*.png' -vf "tile=${n}x1" -frames:v 1 $SP/prev.png
