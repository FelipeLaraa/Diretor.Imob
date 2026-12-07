F="/mnt/c/Users/Felipe/Downloads/Video Decorado Atmosfera Jaguaré.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate,codec_type -of compact "$F"
ffmpeg -v error -y -i "$F" -vf "fps=1,scale=160:-1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='%{pts\:hms}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,tile=10x6" -frames:v 1 dec_cs.png
