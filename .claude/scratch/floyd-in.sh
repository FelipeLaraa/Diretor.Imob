J=~/Downloads/editonny/2026-11-12-floyd-jaguare
mkdir -p $J/bruto $J/frames $J/handoff
for f in /mnt/c/Users/Felipe/Downloads/floyd-bruto/*.mov; do
  b=$(basename "$f" .mov)
  [ -f $J/bruto/$b.mov ] || cp "$f" $J/bruto/
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $J/bruto/$b.mov)
  v=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,color_transfer,r_frame_rate:stream_side_data=rotation -of csv=p=0 $J/bruto/$b.mov | head -2 | tr '\n' ' ')
  echo "$b dur=$d $v"
  ffmpeg -v error -y -i $J/bruto/$b.mov -vf "fps=1/2,scale=-2:320,tile=8x1" -frames:v 1 $J/frames/$b.jpg
done
ls -la $J/frames
