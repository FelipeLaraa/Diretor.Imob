set -e
PY=~/.face-blur/bin/python; $PY /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/story.py
F=~/.local/share/editonny/engine/assets/fonts
B=/mnt/c/Users/Felipe/Downloads/Atmosfera-brutos/UM-DIA.MOV
D=/mnt/c/Users/Felipe/Downloads/decorado-tmp.mp4
OUT=/mnt/c/Users/Felipe/Downloads/teste-bolha-story.mp4
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
ffmpeg -y -v error -ss 8 -t 6 -i $D -ss 18 -t 6 -i $B -loop 1 -i /tmp/st_frame.png -loop 1 -i /tmp/st_mask.png -loop 1 -i /tmp/st_top.png -filter_complex "
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=24,setsar=1[bg];
[1:v]$TM,scale=330:-2,crop=193:356:(iw-193)/2-20:120,fps=24,format=rgba[p];
[3:v]format=gray[m];[p][m]alphamerge[pm];
[2:v]format=rgba[f];[f][pm]overlay=8:8:shortest=1[ph];
[ph]drawbox=x=8:y=8:w=194:h=70:color=black@0.35:t=fill,drawbox=x=20:y=40:w=170:h=4:color=white@0.45:t=fill,drawbox=x=20:y=40:w=56:h=4:color=white:t=fill,drawbox=x=77:y=40:w='min(56,t*12)':h=4:color=white:t=fill[ph2];
[4:v]format=rgba[tp];[ph2][tp]overlay=0:0:shortest=1,drawtext=fontfile=$F/montserrat/Montserrat-Variable.ttf:text='corretor':fontsize=17:fontcolor=white:shadowcolor=black@0.6:shadowx=1:shadowy=1:x=44:y=53[ph3];
[ph3]pad=270:420:30:24:color=black@0,rotate=-4*PI/180:c=none:ow=270:oh=420[rot];
[rot]split[r1][r2];[r2]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.5,boxblur=14[sh];
[bg][sh]overlay=x=14:y=1300-396+16[b1];[b1][r1]overlay=x=10:y=1300-396,
drawtext=fontfile=$F/anton/Anton-Regular.ttf:text='VARANDA':fontsize=96:fontcolor=white:borderw=10:bordercolor=0x12243a:x=(w-text_w)/2:y=1420-text_h/2[v]" \
 -map "[v]" -map 1:a -t 5 -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a aac -movflags +faststart $OUT
ls -la $OUT
ffmpeg -y -v error -ss 2.5 -i $OUT -frames:v 1 -vf scale=540:-2 "/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/mockup-juros-v2-frames/teste-story.jpg"
