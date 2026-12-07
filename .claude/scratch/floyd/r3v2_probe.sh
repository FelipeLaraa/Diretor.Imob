J=~/Downloads/editonny/2026-11-12-floyd-jaguare
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
mkdir -p $J/r3v2/tr
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 $J/r3v2/edit/fala.mp4 </dev/null
ffprobe -v error -show_entries stream=width,height,duration -of csv=p=0 $J/sdr/IMG_9389.mp4 </dev/null
ffmpeg -y -v error -i $J/sdr/IMG_9389.mp4 -vf "fps=1,scale=180:-1,tile=9x3" -frames:v 1 $O/s9389.jpg </dev/null
ffmpeg -y -v error -i $J/r3v2/edit/fala.mp4 -vf "fps=1,scale=180:-1,tile=8x2" -frames:v 1 $O/fala.jpg </dev/null
