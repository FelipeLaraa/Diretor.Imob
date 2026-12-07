M=~/Downloads/editonny/marcas/atmosfera-jaguare/paginas; O=~/Downloads/editonny/2026-11-10-handdraw; ES=~/Downloads/editonny/2026-11-10-erros-esfera
F=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)/fonts; cp "$F/BarlowCondensed-ExtraBold.ttf" /tmp/bc.ttf
ffprobe -v error -show_entries stream=width,height -of csv=p=0 $M/p05.png
W=$(ffprobe -v error -show_entries stream=width -of csv=p=0 $M/p05.png); H=$(ffprobe -v error -show_entries stream=height -of csv=p=0 $M/p05.png)
# fachada (p05, lado esquerdo) 3s + portaria (p19, centro) 2.5s, push-in, esfera atravessando no fim
ffmpeg -y -v error -loop 1 -i $M/../imagens/p05_x268.png -loop 1 -i $M/../imagens/p19_x429.png -framerate 24 -itsoffset 4.6 -i $ES/intro/%04d.png -filter_complex "
[0:v]scale=-2:1920,crop=1080:1920:345:0,setsar=1,scale=2160:3840,zoompan=z='1+0.0012*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=24,setsar=1,trim=0:3,setpts=PTS-STARTPTS[a];
[1:v]scale=-2:1920,crop=1080:1920:233:0,setsar=1,scale=2160:3840,zoompan=z='1+0.0012*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=24,setsar=1,trim=0:2.8,setpts=PTS-STARTPTS[b];
[a][b]concat=n=2:v=1:a=0,format=yuv420p[ab];[ab][2:v]overlay=0:0:eof_action=pass,
drawtext=fontfile=/tmp/bc.ttf:text='SIMULAÇÃO':fontsize=44:fontcolor=white:box=1:boxcolor=black@0.5:boxborderw=12:x=(w-text_w)/2:y=60,
drawtext=fontfile=/tmp/bc.ttf:text='CHEGANDO NO ATMOSFERA':fontsize=110:fontcolor=white:borderw=10:bordercolor=0x0d1724:x=(w-text_w)/2:y=1380:enable='lt(t,4.6)'[v]" -map "[v]" -t 5.8 -r 30 -c:v libx264 -crf 20 -pix_fmt yuv420p $O/ex_fora.mp4
ffmpeg -y -v error -i $O/ex_fora.mp4 -vf "fps=1,scale=160:-1,tile=6x1" -frames:v 1 /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/a72cb0ac-3ac2-4ec2-bf25-7cf0af808a8c/scratchpad/ex.jpg
