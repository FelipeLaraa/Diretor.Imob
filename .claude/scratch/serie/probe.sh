J=~/Downloads/editonny/2026-11-09-erros/edit
for t in 12 30 48; do ffmpeg -v error -y -ss $t -i $J/corretor_cut.mp4 -frames:v 1 -vf scale=270:-2 /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad/f$t.jpg; done
ffprobe -v error -show_entries stream=width,height -of csv $J/corretor_cut.mp4
