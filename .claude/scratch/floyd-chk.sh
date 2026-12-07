V=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
ffmpeg -v error -y -ss 10.0 -i $V -frames:v 1 -vf scale=360:-2 $O/r3a.jpg </dev/null
ffmpeg -v error -y -ss 11.8 -i $V -frames:v 1 -vf scale=360:-2 $O/r3b.jpg </dev/null
ffmpeg -v error -y -i $O/r3a.jpg -i $O/r3b.jpg -filter_complex hstack $O/r3v7chk.jpg </dev/null && echo ok
