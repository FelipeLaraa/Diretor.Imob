O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad; V=/mnt/c/Users/Felipe/Downloads/Floyd-R2-Tour.mp4
ffprobe -v error -show_entries format=size,bit_rate $V
ffmpeg -v error -y -i $V -vf "select='eq(n\,30)+eq(n\,60)+eq(n\,165)+eq(n\,200)+eq(n\,225)',scale=360:-1,tile=5x1" -vsync 0 -frames:v 1 $O/ck.jpg
