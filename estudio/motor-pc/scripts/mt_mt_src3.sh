cd ~/Downloads/editonny/2026-11-26-matheus-serie/work03
ls m_*.jpg | sort -t_ -k2 -n | tr '\n' ' '
ffmpeg -y -loglevel error -framerate 1 -pattern_type glob -i 'm_*.jpg' -vf "tile=9x2" -frames:v 1 msheet.jpg
cp msheet.jpg /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/msheet.jpg
