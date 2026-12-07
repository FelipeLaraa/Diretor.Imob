export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine; D=/mnt/c/Users/Felipe/Downloads
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; tr -d "\r" < v3.sh > /tmp/v3.sh; bash /tmp/v3.sh >/dev/null 2>&1; echo v3 $?
cd $E
for p in "BlackFriday alisiabeats-vinyl-funk-166763.mp3" "Tour bombinsound-promo-advertising-music-down-under-588369.mp3" "Completo bombinsound-promo-advertising-music-down-under-588369.mp3"; do set -- $p
 uv run python helpers/mix_music.py --video $D/Floyd-R2-$1.mp4 --music $D/$2 --below-voice 10 --output /tmp/m_$1.mp4 2>&1 | tail -1
 ffmpeg -v error -y -i /tmp/m_$1.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-$1-Musica.mp4 && echo ok $1
done
