P=$1
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad
C=~/Downloads/editonny/2026-11-26-matheus-serie/contact
ffmpeg -y -loglevel error -i $C/$P.jpg -vf crop=2160:1281:0:0 $SP/sA$P.jpg
ffmpeg -y -loglevel error -i $C/$P.jpg -vf crop=2160:1281:0:1281 $SP/sB$P.jpg
