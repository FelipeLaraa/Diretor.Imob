export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie); cd "$S"
tr -d "\r" < jcompst.py > jst_lf.py; tr -d "\r" < pl.py > pl_lf.py; cp pl_lf.py pl.py.lf; sed -i 's|/pl.py"|/pl_lf.py"|' jst_lf.py
~/.face-blur/bin/python ../story.py || exit 1
ES=~/Downloads/editonny/2026-11-10-erros-esfera; DL=/mnt/c/Users/Felipe/Downloads
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6d4381ba-1e5b-4742-9071-4cef9367bcdd/scratchpad
# nome:T0:metroIni:metroLen:saida
for row in ${ROWS:-"juros-corretor:7.6:45.1:3.4:Juros" "umdia:2.9:16.0:6.9:Um-Dia" "surpresas:2.9:15.6:6.7:Um-Dia-Entrada"}; do
  IFS=: read N T0 MI ML OUTN <<< "$row"
  SRC=$HOME/Downloads/editonny/2026-11-09-$N; J=$HOME/Downloads/editonny/2026-11-10-$N-story-esfera
  rm -rf $J; mkdir -p $J; cp -r $SRC/edit $SRC/dur.json $J/; cp -r $SRC/project $J/; rm -rf $J/project/renders/*
  JOB=$J FACE="${FACE:-140 340 600}" python3 jst_lf.py $N
  D=$(python3 -c "import json;print(json.load(open('$J/dur.json'))['dur'])")
  cd $J/project; python3 build.py compose 2>&1 | grep -iE "error|ok:"
  python3 build.py hf render --quality standard --output renders/v.mp4 2>&1 | grep -iE "^error" | tail -2
  IN=$(python3 -c "print(round($T0-0.55,2))"); OU=$(python3 -c "print(round($D-0.97,2))")
  ffmpeg -y -v error -i renders/v.mp4 -framerate 24 -itsoffset $IN -i $ES/intro/%04d.png -framerate 24 -itsoffset $MI -t $ML -i $ES/mini2/%04d.png -framerate 24 -itsoffset $OU -i $ES/outro/%04d.png \
   -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass[a];[a][2:v]overlay=40:390:eof_action=pass[b];[b][3:v]overlay=0:0:eof_action=repeat[v]" \
   -map "[v]" -map 0:a -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart -t $D $DL/Atmosfera-$OUTN-Story-Esfera.mp4
  ffmpeg -y -v error -i $DL/Atmosfera-$OUTN-Story-Esfera.mp4 -vf "fps=1,scale=180:-1,tile=10x7" -frames:v 1 $O/se_$N.jpg
  echo "done $N"; cd "$S"
done
