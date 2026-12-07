J=~/Downloads/editonny/2026-11-18-floyd-r2/tour; O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad
for f in edit/cut.mp4 project/renders/txt.mp4; do ffprobe -v error -show_entries format=bit_rate -of csv=p=0 $J/$f; done
ffprobe -v error -show_entries stream=bit_rate,width,height -of csv=p=0 $J/project/assets/person.webm
ffprobe -v error -show_entries format=bit_rate -of csv=p=0 $J/raw/sdr.mp4
T=15
ffmpeg -v error -y -ss $T -i $J/edit/cut.mp4 -frames:v 1 -vf crop=540:540:270:500 /tmp/a.png
ffmpeg -v error -y -ss $T -i $J/project/renders/txt.mp4 -frames:v 1 -vf crop=540:540:270:500 /tmp/b.png
ffmpeg -v error -y -c:v libvpx-vp9 -ss $T -i $J/project/assets/person.webm -frames:v 1 -vf "crop=540:540:270:500" /tmp/c.png
ffmpeg -v error -y -ss $T -i /mnt/c/Users/Felipe/Downloads/Floyd-R2-Tour-Musica.mp4 -frames:v 1 -vf crop=540:540:270:500 /tmp/d.png
ffmpeg -v error -y -i /tmp/a.png -i /tmp/b.png -i /tmp/c.png -i /tmp/d.png -filter_complex hstack=4 $O/q.png
