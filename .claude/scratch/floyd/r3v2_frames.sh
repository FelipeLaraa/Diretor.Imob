O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
ffmpeg -y -v error -ss 5.2 -t 7.7 -i ~/Downloads/editonny/2026-11-12-floyd-jaguare/r3v2/edit/cut.mp4 -vf "fps=2,scale=160:-1,tile=8x2" -frames:v 1 $O/seg.jpg </dev/null
