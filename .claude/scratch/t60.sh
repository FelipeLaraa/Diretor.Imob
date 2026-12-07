export PATH=$HOME/.local/bin:$PATH; R=~/Downloads/editonny/2026-11-18-floyd-r2; S="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch"; D=/mnt/c/Users/Felipe/Downloads; J=$R/tour60
set -e
rm -rf $J; mkdir -p $J/raw; cp -r $R/tour/edit $J/edit; cp -r $R/tour/project $J/project; cp $R/tour/plan.json $J/
rm -f $J/project/assets/person.* $J/project/renders/*
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:flags=lanczos,unsharp=5:5:0.8:3:3:0"
ffmpeg -v error -y -i $D/floyd2/IMG_9468.MOV -vf "$TM" -r 60 -c:v libx264 -crf 14 -preset medium -c:a aac -b:a 192k $J/raw/sdr.mp4
F=""; i=0; L=""
for s in "1.4 30.2" "31.5 42.0" "43.3 48.9" "50.2 60.1"; do set -- $s; F="$F[0:v]trim=$1:$2,setpts=PTS-STARTPTS[v$i];[0:a]atrim=$1:$2,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=$(echo "$2-$1-0.04"|bc):d=0.04[a$i];"; L="$L[v$i][a$i]"; i=$((i+1)); done
ffmpeg -v error -y -i $J/raw/sdr.mp4 -filter_complex "${F}${L}concat=n=4:v=1:a=1[cv][ca];[ca]loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]" -map "[cv]" -map "[a]" -r 60 -c:v libx264 -crf 14 -preset fast -g 60 -keyint_min 60 -c:a aac -b:a 192k $J/edit/cut.mp4
python3 - <<P
import json; p="$J/edit/cut_timeline.json"; d=json.load(open(p)); d["fps"]=60.0; d["fps_str"]="60"; d["frames"]=int(d["duration"]*60); json.dump(d,open(p,"w"))
P
echo cut60; date
cd $J/project && python3 tools/person_cutout.py --edit $J/edit --start 0 --end 54.8 | tail -2; date
ffprobe -v error -show_entries stream=r_frame_rate -of csv=p=0 assets/person.webm
cd /tmp && uv run --no-project --with pillow python "$S/card.py" >/dev/null
tr -d "\r" < "$S/fr2.py" > /tmp/fr2.py; cd $HOME/.local/share/editonny/engine
uv run python /tmp/fr2.py tour60 final 2>&1 | grep -E "^ok|ERR" | tail -3; date
ffprobe -v error -show_entries stream=r_frame_rate -of csv=p=0 $J/project/renders/txt.mp4 $D/Floyd-R2-Tour.mp4
