cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes
for r in "15.48 0.22" "28.0 0.7" "2 1"; do set -- $r; ffmpeg -hide_banner -ss $1 -t $2 -i final_v3.mp4 -af volumedetect -f null - 2>&1 | grep mean_volume; done
