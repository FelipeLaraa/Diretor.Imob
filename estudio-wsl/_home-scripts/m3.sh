cd ~/Downloads/editonny/2026-11-27-levvi
mv w/new.mp4 LEVVI-final.mp4; cp LEVVI-final.mp4 /mnt/c/Users/Felipe/Downloads/LEVVI-final.mp4
ls -la LEVVI-final.mp4; ffprobe -v error -show_entries stream=codec_name,r_frame_rate,duration -of csv=p=0 LEVVI-final.mp4
