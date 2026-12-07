cd ~/Downloads/editonny/2026-11-27-levvi
ffmpeg -nostdin -y -v error -i LEVVI-final.mp4 -i w/final_a.wav -map 0:v -map 1:a -c:v copy -af "alimiter=limit=0.83:level=false" -c:a aac -b:a 192k -t 20 -movflags +faststart w/f2.mp4
ffmpeg -nostdin -hide_banner -nostats -i w/f2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
