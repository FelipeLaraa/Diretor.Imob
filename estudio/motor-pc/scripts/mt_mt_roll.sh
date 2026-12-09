F=~/Downloads/editonny/2026-11-26-matheus-serie/work04/v04.mp4
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
ffmpeg -y -loglevel error -ss 9.1 -t 0.4 -i $F -vf "fps=30,crop=1080:340:0:380,scale=360:113,tile=4x4" -frames:v 1 $SP/roll.png
