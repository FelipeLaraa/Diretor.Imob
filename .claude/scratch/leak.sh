HQ=~/Downloads/editonny/Cury-Premium-HQ.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
ffmpeg -y -i $HQ -vf "fps=1,scale=180:-1,tile=10x6" -frames:v 1 $O/contact.jpg 2>/dev/null
