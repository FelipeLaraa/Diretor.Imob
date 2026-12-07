O=~/Downloads/editonny/2026-11-26-matheus-serie
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
ffmpeg -y -loglevel error -ss 19.8 -i $O/13-house-flip.mp4 -frames:v 1 -vf scale=432:768 /tmp/c13.png
ffmpeg -y -loglevel error -ss 25.0 -i $O/05-linha-do-tempo-2-anos.mp4 -frames:v 1 -vf scale=432:768 /tmp/c05.png
ffmpeg -y -loglevel error -i /tmp/c13.png -i /tmp/c05.png -filter_complex hstack $SP/cta2.png
