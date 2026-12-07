export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
R=$J/r3
S=$J/sdr
IMG=$R/project/assets/rosto.jpg
D=25.1
# frames: 0-108 rosto | 108-189 9389 0-2.7 | 189-297 9389 11-14.6 | 297-420 9389 7-11.1 | 420-516 9389 22-25.2 | 516-596 9399 | 596-616 9401 | 616-753 rosto
Z="scale=w='trunc(1080*(1+0.06*t/4.6)/2)*2':h='trunc(1920*(1+0.06*t/4.6)/2)*2':eval=frame:flags=bicubic,crop=1080:1920,setsar=1,fps=30"
ffmpeg -y -v error \
 -loop 1 -framerate 30 -i $IMG \
 -i $S/IMG_9389.mp4 -i $S/IMG_9401.mp4 -i $R/edit/voz.mp3 \
 -filter_complex "
[0:v]split=2[ra][rb];
[ra]trim=end_frame=108,setpts=PTS-STARTPTS,$Z[v0];
[1:v]split=4[a1][a2][a3][a4];
[a1]trim=start=0:end=2.7,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=81[v1];
[a2]trim=start=11:end=14.7,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=108[v2];
[a3]trim=start=7:end=11.2,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=123[v3];
[a4]trim=start=22:end=25.3,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=96[v4];
[2:v]setpts=(PTS-STARTPTS)/0.76,fps=30,setsar=1,trim=end_frame=100[v5];
[rb]trim=end_frame=137,setpts=PTS-STARTPTS,$Z[v7];
[v0][v1][v2][v3][v4][v5][v7]concat=n=7:v=1:a=0,format=yuv420p[v];
[3:a]apad=whole_dur=$D,atrim=0:$D[a]" \
 -map "[v]" -map "[a]" -t $D -r 30 -c:v libx264 -crf 16 -preset fast -g 30 -keyint_min 30 -c:a aac -b:a 192k $R/edit/cut.mp4 || exit 1
python3 -c "
import json
D=$D
json.dump({'dur':D},open('$R/dur.json','w'))
json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=round(D*30),video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$R/edit/cut_timeline.json','w'))"
cp $R/edit/transcripts/voz.json $R/edit/transcripts/cut.json
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,duration -of csv=p=0 $R/edit/cut.mp4
