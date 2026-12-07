J=~/Downloads/editonny/2026-11-18-floyd-r2/tour
ffprobe -v error -select_streams v -show_entries stream=r_frame_rate,avg_frame_rate,nb_frames -of csv=p=0 /mnt/c/Users/Felipe/Downloads/floyd2/IMG_9468.MOV
for f in $J/edit/cut.mp4 $J/project/renders/txt.mp4 $J/project/assets/person.webm /mnt/c/Users/Felipe/Downloads/Floyd-R2-Tour-Musica.mp4; do
 n=$(ffmpeg -hide_banner -i $f -t 20 -vf "mpdecimate=hi=64*2:lo=64:frac=0.1,showinfo" -f null - 2>&1 | grep -c "pts_time"); echo "$(basename $f) unique_in_20s=$n (de 600)"; done
