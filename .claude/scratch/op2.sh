export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine; L=$HOME/.local/share/editonny/visuals/library/music; D=/mnt/c/Users/Felipe/Downloads
cd $E
for p in "B-Animada upbeat/upbeat-poor-but-happy.mp3" "C-Vibrante upbeat/upbeat-letting-go-of-the-past.mp3"; do set -- $p
 uv run python helpers/mix_music.py --video $D/Floyd-R2-BlackFriday.mp4 --music $L/$2 --below-voice 10 --output /tmp/o_$1.mp4 >/dev/null 2>&1
 ffmpeg -v error -y -i /tmp/o_$1.mp4 -c:v copy -c:a aac -b:a 160k $D/Floyd-Trilha-Opcao-$1.mp4 && echo ok $1
done
