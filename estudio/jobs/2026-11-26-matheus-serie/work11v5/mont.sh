# usage: mont.sh outjpg cols width files...
cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work11v5
out=$1; cols=$2; W=$3; shift 3
H=$(( W*1920/1080 ))
n=$#
inp=""; for f in "$@"; do inp="$inp -i $f"; done
fc=""; lab=""; lay=""
i=0; for f in "$@"; do fc="$fc[$i:v]scale=$W:$H[s$i];"; lab="$lab[s$i]"; lay="$lay$(( (i%cols)*W ))_$(( (i/cols)*H ))|"; i=$((i+1)); done
lay=${lay%|}
ffmpeg -y -v error $inp -filter_complex "${fc}${lab}xstack=inputs=$n:layout=$lay" -frames:v 1 -q:v 3 $out < /dev/null
