O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad
ffmpeg -v error -y -ss 15 -i /mnt/c/Users/Felipe/Downloads/Floyd-R2-Tour-Musica.mp4 -frames:v 1 -vf crop=540:540:270:500 /tmp/n.png
ffmpeg -v error -y -i /tmp/d.png -i /tmp/n.png -filter_complex hstack=2 $O/q3.png 2>&1; ls -la /mnt/c/Users/Felipe/Downloads/Floyd-R2-*Musica.mp4
