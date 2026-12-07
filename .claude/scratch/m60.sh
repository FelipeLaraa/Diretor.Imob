export PATH=$HOME/.local/bin:$PATH; D=/mnt/c/Users/Felipe/Downloads; O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad
ffprobe -v error -show_entries stream=r_frame_rate,nb_frames -show_entries format=bit_rate -of csv=p=0 $D/Floyd-R2-Tour.mp4
cd $HOME/.local/share/editonny/engine
uv run python helpers/mix_music.py --video $D/Floyd-R2-Tour.mp4 --music $D/promo.mp3 --below-voice 10 --output /tmp/m60.mp4 2>&1 | tail -1
ffmpeg -v error -y -i /tmp/m60.mp4 -c:v copy -c:a aac -b:a 160k -movflags +faststart $D/Floyd-R2-Tour-Musica-60fps.mp4 && echo ok
ffprobe -v error -show_entries stream=r_frame_rate -of csv=p=0 $D/Floyd-R2-Tour-Musica-60fps.mp4
ffmpeg -v error -y -i $D/Floyd-R2-Tour-Musica-60fps.mp4 -vf "select='eq(n\,60)+eq(n\,330)+eq(n\,400)+eq(n\,900)',scale=360:-1,tile=4x1" -vsync 0 -frames:v 1 $O/ck60.jpg
