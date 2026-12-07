export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine; L=$HOME/.local/share/editonny/visuals/library/music; D=/mnt/c/Users/Felipe/Downloads
cd $E
for p in "BlackFriday groove/groove-make-money.mp3" "Tour upbeat/upbeat-blue-skies.mp3" "Completo groove/groove-make-money.mp3"; do set -- $p
 uv run python helpers/mix_music.py --video $D/Floyd-R2-$1.mp4 --music $L/$2 --below-voice 20 --output /tmp/m_$1.mp4 2>&1 | tail -2
 ffmpeg -v error -y -i /tmp/m_$1.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-$1-Musica.mp4; ls -la $D/Floyd-R2-$1-Musica.mp4
done
