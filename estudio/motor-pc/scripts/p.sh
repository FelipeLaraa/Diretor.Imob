cd ~/Downloads/editonny/2026-11-27-levvi
ffmpeg -hide_banner -nostats -i LEVVI-final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -3
cp LEVVI-final.mp4 /mnt/c/Users/Felipe/Downloads/LEVVI-final.mp4; ls -la LEVVI-final.mp4 /mnt/c/Users/Felipe/Downloads/LEVVI-final.mp4
ffprobe -v error -show_entries stream=codec_name,r_frame_rate,width,height,duration -of csv=p=0 LEVVI-final.mp4
