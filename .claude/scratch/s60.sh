export PATH=$HOME/.local/bin:$PATH; R=~/Downloads/editonny/2026-11-18-floyd-r2; S="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch"; D=/mnt/c/Users/Felipe/Downloads; F=$D/floyd2; J=$R/stand60
set -e
rm -rf $J; mkdir -p $J/raw; cp -r $R/stand/edit $J/edit; cp -r $R/stand/project $J/project; cp $R/stand/plan.json $J/
rm -f $J/project/assets/person.* $J/project/renders/*
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:flags=lanczos,unsharp=5:5:0.8:3:3:0"
ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 $F/IMG_9471.MOV
ffmpeg -v error -y -ss 1.7 -t 22.2 -i $F/IMG_9471.MOV -vf "$TM" -r 60 -af "afade=t=in:d=0.02,loudnorm=I=-14:TP=-1:LRA=11,aresample=48000" -c:v libx264 -crf 14 -preset medium -g 60 -keyint_min 60 -c:a aac -b:a 192k $J/edit/cut.mp4
python3 - <<P
import json; p="$J/edit/cut_timeline.json"; d=json.load(open(p)); d["fps"]=60.0; d["fps_str"]="60"; d["frames"]=int(d["duration"]*60); json.dump(d,open(p,"w")); print(d["duration"])
P
cd $J/project && python3 tools/person_cutout.py --edit $J/edit --start 0 --end 22.2 | tail -1
tr -d "\r" < "$S/fr2.py" > /tmp/fr2.py; cd $HOME/.local/share/editonny/engine
uv run python /tmp/fr2.py stand60 final 2>&1 | grep -E "^ok|ERR" | tail -3
cp $D/Floyd-R2-BlackFriday.mp4 $F/Floyd-R2-BlackFriday.mp4 && rm $D/Floyd-R2-BlackFriday.mp4
uv run python helpers/mix_music.py --video $F/Floyd-R2-BlackFriday.mp4 --music $F/vinyl.mp3 --below-voice 10 --output /tmp/b60.mp4 2>&1 | tail -1
ffmpeg -v error -y -i /tmp/b60.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-BlackFriday-Musica-60fps.mp4
ffprobe -v error -show_entries stream=r_frame_rate -of csv=p=0 $D/Floyd-R2-BlackFriday-Musica-60fps.mp4
tr -d "\r" < "$S/v3.sh" | sed -e "s#cd /mnt/c/Users/Felipe/Downloads;#cd $F;#" -e 's#-map "\[a\]" -c:v#-map "[a]" -r 60 -c:v#' > /tmp/v3c.sh; bash /tmp/v3c.sh >/dev/null 2>&1
uv run python helpers/mix_music.py --video $F/Floyd-R2-Completo.mp4 --music $D/promo.mp3 --below-voice 10 --output /tmp/c60.mp4 2>&1 | tail -1
ffmpeg -v error -y -i /tmp/c60.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-Completo-Musica-60fps.mp4
ffprobe -v error -show_entries stream=r_frame_rate -of csv=p=0 $D/Floyd-R2-Completo-Musica-60fps.mp4; echo FIM
