J=~/Downloads/editonny/2026-11-18-floyd-r2/tour; O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
ffmpeg -v error -y -ss 16.4 -i /mnt/c/Users/Felipe/Downloads/floyd2/IMG_9468.MOV -frames:v 1 -vf "$TM,crop=1080:1080:540:1000,scale=540:540" /tmp/r.png
ffmpeg -v error -y -ss 16.4 -i $J/raw/sdr.mp4 -frames:v 1 -vf crop=540:540:270:500 /tmp/s.png
ffmpeg -v error -y -ss 5 -i $J/raw/sdr.mp4 -frames:v 1 -vf crop=540:540:270:500 /tmp/g.png
ffmpeg -v error -y -i /tmp/r.png -i /tmp/s.png -i /tmp/g.png -filter_complex hstack=3 $O/q2.png
