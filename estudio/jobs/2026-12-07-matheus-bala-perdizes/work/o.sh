cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes
ffmpeg -y -v error -i final_v2.mp4 -vf "select='not(mod(n,6))*between(t,5.8,9.4)',scale=216:-1,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=18:x=4:y=4,tile=10x1" -frames:v 1 -vsync 0 work/mid.jpg
