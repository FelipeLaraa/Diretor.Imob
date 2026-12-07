export PATH=$HOME/.local/bin:$PATH; F=/mnt/c/Users/Felipe/Downloads/floyd2; D=/mnt/c/Users/Felipe/Downloads
tr -d "\r" < "/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch/v3.sh" | sed -e "s#cd /mnt/c/Users/Felipe/Downloads;#cd $F;#" -e 's#setpts=PTS-STARTPTS\[v1\]#setpts=PTS-STARTPTS,fps=60[v1]#' -e 's#setpts=PTS-STARTPTS\[v2\]#setpts=PTS-STARTPTS,fps=60[v2]#' -e 's#-map "\[a\]" -c:v#-map "[a]" -r 60 -c:v#' > /tmp/v3c.sh
grep -c "fps=60" /tmp/v3c.sh; bash /tmp/v3c.sh >/dev/null 2>&1
ffprobe -v error -show_entries stream=r_frame_rate -of csv=p=0 $F/Floyd-R2-Completo.mp4
cd $HOME/.local/share/editonny/engine
uv run python helpers/mix_music.py --video $F/Floyd-R2-Completo.mp4 --music $D/promo.mp3 --below-voice 10 --output /tmp/c60.mp4 2>&1 | tail -1
ffmpeg -v error -y -i /tmp/c60.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-Completo-Musica-60fps.mp4 && ffprobe -v error -show_entries stream=r_frame_rate -of csv=p=0 $D/Floyd-R2-Completo-Musica-60fps.mp4
