J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
mkdir -p $J/frames; cd $J/bruto
for n in 9389 9399 9400 9401; do
 d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 IMG_$n.mov)
 ffprobe -v error -show_entries stream=codec_type -of csv=p=0 IMG_$n.mov | sort | uniq -c | tr '\n' ' '; echo "$n dur=$d"
 ffmpeg -y -v error -i IMG_$n.mov -vf "fps=3/$d,scale=360:-2,tile=3x1" -frames:v 1 $J/frames/b_$n.jpg
 ffmpeg -hide_banner -i IMG_$n.mov -af volumedetect -vn -f null - 2>&1 | grep mean_vol
done
cp $J/frames/b_*.jpg /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/987958c4-7862-42f1-9e85-cf4f45f41fde/scratchpad/ 2>&1
