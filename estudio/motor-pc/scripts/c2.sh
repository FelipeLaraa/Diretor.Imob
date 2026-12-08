cd ~/Downloads/editonny/2026-11-27-levvi
~/.local/share/editonny/engine/.venv/bin/python -W ignore ~/av.py >/dev/null
T0=$(date +%s)
ffmpeg -y -v error -i w/stretch.mp4 -i w/card.mp4 -i w/final_a.wav -filter_complex "
[0:v][1:v]xfade=transition=fade:duration=0.5:offset=16.8,format=yuv420p,ass=w/subs.ass:fontsdir=fonts,trim=duration=20,setpts=PTS-STARTPTS[v]" -map "[v]" -map 2:a -c:v libx264 -crf 17 -preset slow -r 60 -pix_fmt yuv420p -c:a aac -b:a 192k -t 20 -movflags +faststart LEVVI-final.mp4
echo $(( $(date +%s)-T0 )) > w/comp2_time.txt; cat w/comp2_time.txt
ffmpeg -y -v error -i LEVVI-final.mp4 -vf "fps=2,scale=216:-1,tile=8x5" -frames:v 1 -q:v 3 contact.jpg
cp contact.jpg /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/contact.jpg
ffmpeg -y -v error -ss 9.4 -i LEVVI-final.mp4 -frames:v 1 /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/f1.png
ffmpeg -hide_banner -nostats -i LEVVI-final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary
