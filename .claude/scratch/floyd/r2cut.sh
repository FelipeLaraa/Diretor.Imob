export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
R=$J/r2
S=$J/sdr
P0=$HOME/Downloads/editonny/2026-11-09-juros-corretor/project
if [ ! -d $R/project ]; then
  cp -r $P0 $R/project; rm -rf $R/project/renders/* $R/project/compositions/scenes/*.html $R/project/assets/cut.mp4
  cp ~/scr/serie/fonts/Oswald.ttf ~/scr/serie/fonts/BarlowCondensed-Bold.ttf $R/project/assets/fonts/
fi
D=19.5
mkdir -p $R/edit/transcripts
# frames: 0-90 9389 0-3.9 @1.3x | 90-165 banheiro 4.0-6.5 | 165-285 cozinha 11-15 | 285-405 sala 16-18.2 + 22-23.8 (zoom) | 405-485 9399 | 485-539 9401 | 539-621 9400+clone
ZM="scale=w='trunc(1080*(1+0.07*t/2.0)/2)*2':h='trunc(1920*(1+0.07*t/2.0)/2)*2':eval=frame:flags=bicubic,crop=1080:1920,setsar=1,fps=30"
ffmpeg -y -v error \
 -i $S/IMG_9389.mp4 -i $S/IMG_9401.mp4 -i $S/IMG_9400.mp4 \
 -f lavfi -i anullsrc=r=48000:cl=stereo \
 -filter_complex "
[0:v]split=5[a1][a2][a3][a4][a5];
[a1]trim=start=0:end=3.95,setpts=(PTS-STARTPTS)/1.3,fps=30,setsar=1,trim=end_frame=90[v0];
[a2]trim=start=4:end=6.6,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=75[v1];
[a3]trim=start=11:end=14.0,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=90[v2];
[a4]trim=start=15.2:end=18.4,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=93,$ZM[v3a];
[a5]trim=start=22:end=23.9,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=54,$ZM[v3b];
[1:v]setpts=(PTS-STARTPTS)/0.76,fps=30,setsar=1,trim=end_frame=100[v4];
[2:v]fps=30,setsar=1,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1,trim=end_frame=82[v6];
[v0][v1][v2][v3a][v3b][v4][v6]concat=n=7:v=1:a=0,format=yuv420p[v]" \
 -map "[v]" -map 3:a -t $D -r 30 -c:v libx264 -crf 16 -preset fast -g 30 -keyint_min 30 -c:a aac -b:a 128k $R/edit/cut.mp4 || exit 1
python3 -c "
import json
D=$D
json.dump({'dur':D},open('$R/dur.json','w'))
json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=round(D*30),video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$R/edit/cut_timeline.json','w'))
json.dump({'words':[],'segments':[],'duration':D,'language':'pt'},open('$R/edit/transcripts/cut.json','w'))" 2>&1 || true
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,duration -of csv=p=0 $R/edit/cut.mp4
