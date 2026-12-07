J=~/Downloads/editonny/2026-11-18-floyd-r2/tour; O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad/ss; mkdir -p $O
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:flags=lanczos"
# cut t=3.0 -> src 4.4 (frame with face, before photo/text? text at 4.7). use t=3.6 (src 5.0)
T=3.6; S=5.0; C="crop=500:500:290:500"
ffmpeg -v error -y -ss $S -i /mnt/c/Users/Felipe/Downloads/floyd2/IMG_9468.MOV -frames:v 1 -vf "$TM,$C" $O/0raw.png
ffmpeg -v error -y -ss $S -i $J/raw/sdr2.mp4 -frames:v 1 -vf "$C" $O/1sdr.png
ffmpeg -v error -y -ss $T -i $J/edit/cut.mp4 -frames:v 1 -vf "$C" $O/2cut.png
ffmpeg -v error -y -ss $T -i $J/project/renders/txt.mp4 -frames:v 1 -vf "$C" $O/3hf.png
ffmpeg -v error -y -c:v libvpx-vp9 -ss $T -i $J/project/assets/person.webm -frames:v 1 -vf "format=rgba,$C" $O/4person.png
ffmpeg -v error -y -ss $T -i /mnt/c/Users/Felipe/Downloads/Floyd-R2-Tour-Musica.mp4 -frames:v 1 -vf "$C" $O/5final.png
for f in 1sdr 2cut 3hf 4person 5final; do printf "%s " $f; ffmpeg -i $O/0raw.png -i $O/$f.png -filter_complex "[1]format=yuv420p[b];[0]format=yuv420p[a];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*"; done
ffprobe -v error -show_entries stream=codec_name,bit_rate -of csv=p=0 $J/project/assets/person.webm; ffprobe -v error -show_entries format=bit_rate -of csv=p=0 $J/project/assets/person.webm
ffmpeg -v error -y -i $O/0raw.png -i $O/2cut.png -i $O/3hf.png -i $O/5final.png -filter_complex hstack=4 $O/stages.png
