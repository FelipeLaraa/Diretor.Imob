cd ~/Downloads/editonny/2026-12-08-gato-perdizes; mkdir -p v2 && cd v2
ffprobe -v error -show_entries stream=r_frame_rate,nb_frames,duration,width,height -of csv in/x 2>/dev/null
ffprobe -v error -show_entries stream=r_frame_rate,duration,width,height -of csv ../in/gato-3d.mp4
for r in "3.8 6.0 a" "8.4 10.0 b" "11.8 15.2 c"; do set -- $r
ffmpeg -y -v error -ss $1 -to $2 -i ../in/gato-3d.mp4 -vf "fps=10,scale=216:384,drawtext=text='%{pts\:hms}':fontcolor=white:fontsize=18:x=4:y=4,tile=12x3" -frames:v 1 s_$3.jpg; done
ls
