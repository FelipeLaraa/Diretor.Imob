J=~/Downloads/editonny/2026-11-18-floyd-r2/tour; O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad
mkdir -p $O; ffmpeg -v error -y -i "/mnt/g/x" 2>/dev/null
ffmpeg -v error -y -ss 0 -t 2.4 -i $J/edit/cut.mp4 -vf "fps=2.5,scale=270:-1,tile=6x1" -frames:v 1 $O/hook.jpg
ffmpeg -v error -y -ss 4.6 -t 2.2 -i $J/project/renders/txt.mp4 -vf "fps=2,scale=270:-1,tile=5x1" -frames:v 1 $O/sem.jpg
cd $J/project && python3 build.py hf render --help 2>&1 | grep -i -A3 quality | head; ls ~/Downloads/editonny/2026-11-18-floyd-r2/tour/raw; ffprobe -v error -select_streams v -show_entries stream=width,height,bit_rate /mnt/c/Users/Felipe/Downloads/floyd2/IMG_9468.MOV
