export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie); cd "$S"
tr -d "\r" < ia.py > ia_lf.py
DEC="/mnt/c/Users/Felipe/Downloads/Video Decorado Atmosfera Jaguaré.mp4"
P0=$HOME/Downloads/editonny/2026-11-09-juros-corretor/project
ES=~/Downloads/editonny/2026-11-10-erros-esfera; DL=/mnt/c/Users/Felipe/Downloads
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
declare -A SEG INTRO MINI ML SRC OUTN
SEG[aluguel]="0:3.3:0 18:4.4:1 24:3.6:1 38:6.5:1 46:6.9:1 10:2.6:0 14:2.9:0 7.5:2.6:0 28:2.5:0 20:4.0:1 50:4.1:1 40:4.5:0 51.5:5.8:0"
SEG[surpresas]="0:4.7:0 18:4.3:0 3.6:2.4:0 14:3.0:0 16:2.7:0 28:4.6:0 30.6:2.1:0 42:3.5:0 6:2.2:0 8:3.0:0 10:3.9:0 20:6.6:1 50:5.3:1 53:4.3:0"
INTRO[aluguel]=7.15; INTRO[surpresas]=4.15; MINI[aluguel]=39.3; ML[aluguel]=4.1; MINI[surpresas]=43.0; ML[surpresas]=5.3
SRC[aluguel]=v1; SRC[surpresas]=v2; OUTN[aluguel]=Aluguel-Parcela-IA; OUTN[surpresas]=3-Surpresas-IA
for N in ${ONLY:-aluguel surpresas}; do
  J=$HOME/Downloads/editonny/2026-11-10-ia-$N; rm -rf $J; mkdir -p $J
  cp -r $HOME/Downloads/editonny/2026-11-06-serie/${SRC[$N]}/edit $J/edit
  A=$J/edit/voz_cut.mp4; mv $J/edit/cut.mp4 $A
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $A)
  F=""; C=""; i=0
  for s in ${SEG[$N]}; do IFS=: read a d bl <<< "$s"
    x="[1:v]trim=$a:$(python3 -c "print($a+$d)"),setpts=PTS-STARTPTS,delogo=x=128:y=383:w=226:h=80,scale=1088:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=30"
    [ "$bl" = 1 ] && x="$x,gblur=sigma=28,eq=brightness=-0.18:saturation=0.8"
    F="$F$x[b$i];"; C="$C[b$i]"; i=$((i+1)); done
  ffmpeg -y -v error -i $A -i "$DEC" -filter_complex "${F}${C}concat=n=$i:v=1:a=0,tpad=stop_mode=clone:stop_duration=3,trim=0:$D,setpts=PTS-STARTPTS,format=yuv420p[v]" -map "[v]" -map 0:a -t $D -r 30 -c:v libx264 -crf 16 -preset fast -g 30 -keyint_min 30 -c:a aac -b:a 192k $J/edit/cut.mp4 || exit 1
  python3 -c "
import json;D=$D;json.dump({'dur':D},open('$J/dur.json','w'));json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=int(D*30),video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$J/edit/cut_timeline.json','w'))"
  python3 ia_lf.py $N $D || exit 1
  V=ia-$N; cp -r $P0 $J/project; rm -rf $J/project/renders/* $J/project/compositions/scenes/*.html
  cp "$S/$V.html" $J/project/compositions/scenes/$V.html
  cd $J/project
  python3 -c "
import json;d=json.load(open('project.json'));d['title']='$V';d['edit']='../edit'
d['sounds']=json.load(open('$S/$V.sfx.json'))
d['scenes']=[{'file':'compositions/scenes/$V.html','start':0,'end':$D}];json.dump(d,open('project.json','w'),ensure_ascii=False,indent=2)"
  python3 build.py compose 2>&1 | grep -iE "error|ok:"
  python3 build.py hf render --quality standard --output renders/v.mp4 2>&1 | grep -iE "^error" | tail -2
  OU=$(python3 -c "print(round($D-0.97,2))")
  ffmpeg -y -v error -i renders/v.mp4 -framerate 24 -itsoffset ${INTRO[$N]} -i $ES/intro/%04d.png -framerate 24 -itsoffset ${MINI[$N]} -t ${ML[$N]} -i $ES/mini2/%04d.png -framerate 24 -itsoffset $OU -i $ES/outro/%04d.png \
   -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass[a];[a][2:v]overlay=40:390:eof_action=pass[b];[b][3:v]overlay=0:0:eof_action=repeat[v]" \
   -map "[v]" -map 0:a -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart -t $D $DL/Atmosfera-${OUTN[$N]}.mp4
  ffmpeg -y -v error -i $DL/Atmosfera-${OUTN[$N]}.mp4 -vf "fps=1,scale=180:-1,tile=10x6" -frames:v 1 $O/ia_$N.jpg
  echo "done $N $D"; cd "$S"
done
