python3 "$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd)/r1_cut.py"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r1
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/987958c4-7862-42f1-9e85-cf4f45f41fde/scratchpad
ffprobe -v error -show_entries format=duration -of csv=p=0 $J/edit/cut.mp4
ffmpeg -y -v error -i $J/edit/cut.mp4 -vf "fps=1,scale=180:-1,tile=9x3" -frames:v 1 $O/r1cut.jpg
