export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; tr -d "\r" < fr2.py > /tmp/fr2.py
cd $E; uv run python /tmp/fr2.py stand place 2>&1 | tail -1; uv run python /tmp/fr2.py stand final 2>&1 | grep -E "^ok|ERR|Error" | tail -3
D=/mnt/c/Users/Felipe/Downloads; uv run python helpers/mix_music.py --video $D/Floyd-R2-BlackFriday.mp4 --music $HOME/.local/share/editonny/visuals/library/music/upbeat/upbeat-poor-but-happy.mp3 --below-voice 10 --output /tmp/bf.mp4 2>&1 | tail -1
ffmpeg -v error -y -i /tmp/bf.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-BlackFriday-Musica.mp4 && echo FEITO
