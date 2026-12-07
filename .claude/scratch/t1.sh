J=~/Downloads/editonny/2026-11-12-floyd-jaguare
mkdir -p $J/handoff
ls -la $J $J/bruto
for f in $J/bruto/*; do echo "== $f"; ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,color_transfer,r_frame_rate,duration:stream_side_data=rotation -of compact $f; done
