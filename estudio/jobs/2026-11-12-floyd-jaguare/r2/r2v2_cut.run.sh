export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
R=$J/r2
S=$J/sdr
D=15.5
s=$(date +%s)
# 9389 (so ele) + 9398 CTA. Azul neon das janelas dessaturado (huesaturation b+c). Nunca 9399/9400/9401.
HS="huesaturation=colors=b+c:saturation=-1:intensity=0:strength=10:lightness=1"
ZM="scale=w='trunc(1080*(1+0.07*t/2.0)/2)*2':h='trunc(1920*(1+0.07*t/2.0)/2)*2':eval=frame:flags=bicubic,crop=1080:1920,setsar=1,fps=30"
# frames: porta 90 | banheiro 39 (src 4.0-5.3; 4.3-5.3 do v1 cortado) | cozinha 90 | sala 93 + 54 | CTA face 87 + 12 de respiro (clone)
ffmpeg -y -v error \
 -i $S/IMG_9389.mp4 -i $S/IMG_9398.mp4 -f lavfi -i anullsrc=r=48000:cl=stereo -f lavfi -i anullsrc=r=48000:cl=stereo \
 -filter_complex "
[0:v]split=5[a1][a2][a3][a4][a5];
[a1]trim=start=0:end=3.95,setpts=(PTS-STARTPTS)/1.3,fps=30,setsar=1,trim=end_frame=90,$HS[v0];
[a2]trim=start=4:end=5.4,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=39,$HS[v1];
[a3]trim=start=11:end=14.0,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=90,$HS[v2];
[a4]trim=start=15.2:end=18.4,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=93,$HS,$ZM[v3a];
[a5]trim=start=22:end=23.9,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=54,$HS,$ZM[v3b];
[1:v]trim=start=12.85:end=15.85,setpts=PTS-STARTPTS,fps=30,setsar=1,trim=end_frame=87,tpad=stop_mode=clone:stop=12[v4];
[v0][v1][v2][v3a][v3b][v4]concat=n=6:v=1:a=0,format=yuv420p[v];
[1:a]atrim=start=12.85:end=15.75,asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,highpass=f=90,acompressor=threshold=-20dB:ratio=3:attack=10:release=200:makeup=2,equalizer=f=3000:t=q:w=1:g=2,afade=t=in:d=0.03,afade=t=out:st=2.85:d=0.05[vc];
[2:a]atrim=duration=12.2,asetpts=PTS-STARTPTS[s0];[3:a]atrim=duration=0.4,asetpts=PTS-STARTPTS[s1];[s0][vc][s1]concat=n=3:v=0:a=1[a]" \
 -map "[v]" -map "[a]" -t $D -r 30 -c:v libx264 -crf 16 -preset fast -g 30 -keyint_min 30 -c:a aac -b:a 160k $R/edit/cut.mp4 </dev/null || exit 1
python3 -c "
import json
D=$D
json.dump({'dur':D},open('$R/dur.json','w'))
json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=round(D*30),video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$R/edit/cut_timeline.json','w'))
json.dump({'words':[],'segments':[],'duration':D,'language':'pt'},open('$R/edit/transcripts/cut.json','w'))"
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,duration -of csv=p=0 $R/edit/cut.mp4 </dev/null
echo "cut secs: $(( $(date +%s) - s ))"
