export PATH=$HOME/.local/bin:$PATH; S="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch"; D=/mnt/c/Users/Felipe/Downloads; F=$D/floyd2; O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad
python3 "$S/p7.py" || exit 1
tr -d "\r" < "$S/fr2.py" > /tmp/fr2.py
cd /tmp && uv run --no-project --with pillow python "$S/card.py" >/dev/null
cd $HOME/.local/share/editonny/engine
uv run python /tmp/fr2.py stand60 final 2>&1 | grep -E "^ok|ERR" | tail -3; mv $D/Floyd-R2-BlackFriday.mp4 $F/
uv run python /tmp/fr2.py tour60 final 2>&1 | grep -E "^ok|ERR" | tail -3; mv $D/Floyd-R2-Tour.mp4 $F/
tr -d "\r" < "$S/v3.sh" | sed -e "s#cd /mnt/c/Users/Felipe/Downloads;#cd $F;#" -e 's#-map "\[a\]" -c:v#-map "[a]" -r 60 -c:v#' > /tmp/v3c.sh; bash /tmp/v3c.sh >/dev/null 2>&1
for p in "BlackFriday vinyl.mp3" "Tour promo.mp3" "Completo promo.mp3"; do set -- $p
 uv run python helpers/mix_music.py --video $F/Floyd-R2-$1.mp4 --music $F/$2 --below-voice 10 --output /tmp/m_$1.mp4 2>&1 | tail -1
 ffmpeg -v error -y -i /tmp/m_$1.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-$1-Musica-60fps.mp4 && echo ok $1; done
ffmpeg -v error -y -ss 0.9 -t 1.2 -i $D/Floyd-R2-BlackFriday-Musica-60fps.mp4 -vf "fps=6,scale=240:-1,tile=7x1" -frames:v 1 $O/fx.jpg
echo FIM
