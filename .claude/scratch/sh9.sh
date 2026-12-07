export PATH=$HOME/.local/bin:$PATH; J=~/Downloads/editonny/2026-11-18-floyd-r2/tour; S="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch"; D=/mnt/c/Users/Felipe/Downloads
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:flags=lanczos,unsharp=5:5:0.8:3:3:0,fps=30"
ffmpeg -v error -y -i $D/floyd2/IMG_9468.MOV -vf "$TM" -c:v libx264 -crf 14 -preset medium -c:a aac -b:a 192k $J/raw/sdr2.mp4 || exit 1
F=""; i=0; L=""
for s in "1.4 30.2" "31.5 42.0" "43.3 48.9" "50.2 60.1"; do set -- $s; F="$F[0:v]trim=$1:$2,setpts=PTS-STARTPTS[v$i];[0:a]atrim=$1:$2,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=$(echo "$2-$1-0.04"|bc):d=0.04[a$i];"; L="$L[v$i][a$i]"; i=$((i+1)); done
ffmpeg -v error -y -i $J/raw/sdr2.mp4 -filter_complex "${F}${L}concat=n=4:v=1:a=1[cv][ca];[ca]loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[a]" -map "[cv]" -map "[a]" -r 30 -c:v libx264 -crf 14 -preset fast -g 30 -keyint_min 30 -c:a aac -b:a 192k $J/edit/cut.mp4 || exit 1
cd /tmp && uv run --no-project --with pillow python "$S/card.py" >/dev/null
tr -d "\r" < "$S/fr2.py" > /tmp/fr2.py; tr -d "\r" < "$S/v3.sh" > /tmp/v3.sh
cd $HOME/.local/share/editonny/engine; uv run python /tmp/fr2.py tour final 2>&1 | grep -E "^ok|ERR" | tail -2
bash /tmp/v3.sh >/dev/null; echo v3
cd "$S"; bash "$S/mx.sh" "Tour promo.mp3" "Completo promo.mp3" 2>&1 | grep ok
