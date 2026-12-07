O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/5158c620-bddb-43a4-b93c-467425d21f1f/scratchpad
ffmpeg -v error -y -ss 5.8 -i /mnt/c/Users/Felipe/Downloads/Floyd-R2-Tour.mp4 -frames:v 1 -vf scale=360:-1 $O/za.jpg
ffmpeg -v error -y -ss 54.0 -i /mnt/c/Users/Felipe/Downloads/Floyd-R2-Tour.mp4 -frames:v 1 -vf scale=360:-1 $O/zb.jpg
ffmpeg -v error -y -ss 20 -i /mnt/c/Users/Felipe/Downloads/Floyd-R2-BlackFriday.mp4 -frames:v 1 -vf scale=360:-1 $O/zc.jpg
ffmpeg -v error -y -i $O/za.jpg -i $O/zb.jpg -i $O/zc.jpg -filter_complex hstack=3 $O/zz.jpg
