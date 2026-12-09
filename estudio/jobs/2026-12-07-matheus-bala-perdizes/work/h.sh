cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
ffmpeg -y -v error -i ../in/perdizes.mp4 -vf "select='not(mod(n,8))*lt(t,4.5)',scale=180:-1,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=18:x=4:y=4,tile=8x2" -frames:v 1 -vsync 0 bru.jpg
