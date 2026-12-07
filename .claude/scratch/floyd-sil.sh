J=~/Downloads/editonny/2026-11-12-floyd-jaguare
for r in "0 6.2" "15.5 3.6"; do set -- $r; echo "== 9395 $1+$2 n=-30 d=0.12"
ffmpeg -hide_banner -nostats -ss $1 -t $2 -i $J/sdr/IMG_9395.mp4 -af silencedetect=n=-30dB:d=0.12 -f null - 2>&1 </dev/null | grep -oE "silence_(start|end): [0-9.]+" | awk -v o=$1 '{printf "%s %.2f\n",$1,$2+o}'; done
