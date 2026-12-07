O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad
ffmpeg -v error -y -i /mnt/c/Users/Felipe/Downloads/Floyd-R2-BlackFriday-Musica-60fps.mp4 -vf "fps=0.5,scale=200:-1,tile=6x2" -frames:v 1 $O/bf60.jpg
ffmpeg -v error -y -ss 8 -t 6 -i /mnt/c/Users/Felipe/Downloads/Floyd-R2-Completo-Musica-60fps.mp4 -vf "fps=1,scale=200:-1,tile=6x1" -frames:v 1 $O/c60.jpg
