export PATH=$HOME/.local/bin:$PATH; D=/mnt/c/Users/Felipe/Downloads; cd $HOME/.local/share/editonny/engine
mixone(){ uv run python helpers/mix_music.py --video $D/Floyd-R2-$1.mp4 --music "$2" --below-voice 10 --output /tmp/m_$1.mp4 2>&1 | tail -1; ffmpeg -v error -y -i /tmp/m_$1.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-$1-Musica.mp4 && echo ok $1; }
for a in "$@"; do set -- $a; mixone $1 "$D/$2"; done
