F=/mnt/c/Users/Felipe/Downloads/Atmosfera-3Erros-Story-Esfera-v2.mp4
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/a72cb0ac-3ac2-4ec2-bf25-7cf0af808a8c/scratchpad
ffprobe -v error -show_entries format=duration:stream=r_frame_rate,width,height -of csv=p=0 "$F"
ffmpeg -y -v error -i "$F" -vf "fps=1,scale=135:240,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='%{pts\:hms}':x=2:y=2:fontsize=14:fontcolor=yellow:box=1:boxcolor=black,tile=12x6" -frames:v 1 $SP/e3.jpg
ls ~/Downloads/editonny/2026-11-10-erros-story-esfera-v2 ~/Downloads/editonny/2026-11-10-erros-story-esfera-v2/edit 2>/dev/null | head -40
