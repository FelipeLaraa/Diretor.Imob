cd ~/Downloads/editonny/2026-11-27-levvi
START=$(date +%s)
ffmpeg -y -v error -i limpo.mp4 -an -filter_complex "
[0:v]trim=0:6.5,setpts=(PTS-STARTPTS)*1.5,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1[a];
[0:v]trim=6.5,setpts=(PTS-STARTPTS)*2.15,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1[b];
[a][b]concat=n=2:v=1:a=0,setsar=1,scale=1080:1920:flags=lanczos,eq=saturation=1.10:contrast=1.04:brightness=0.01,unsharp=5:5:0.5,fps=60,trim=duration=17.3,setpts=PTS-STARTPTS[v]" -map "[v]" -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -r 60 w/stretch.mp4
echo $(( $(date +%s)-START )) > w/vid_time.txt
ffprobe -v error -count_frames -show_entries stream=nb_read_frames,duration -of csv=p=0 w/stretch.mp4 >> w/vid_time.txt
