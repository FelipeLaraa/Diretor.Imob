OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
rm -f /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Passos.mp4
ffmpeg -hide_banner -nostats -i $OUT -af ebur128=peak=true -f null - 2>&1 </dev/null | grep -E "I:|Peak:|LRA:" | tail -4
ffmpeg -y -v error -ss 7.6 -i $OUT -frames:v 1 -vf scale=540:-1 $O/f76.jpg </dev/null
ffmpeg -y -v error -ss 2.0 -i $OUT -frames:v 1 -vf scale=540:-1 $O/f20.jpg </dev/null
ls /mnt/c/Users/Felipe/Downloads/Floyd/
