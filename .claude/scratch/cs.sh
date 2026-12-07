F=/mnt/c/Users/Felipe/Downloads/reels_atmosfera_avatar.mp4
ffprobe -v error -show_entries format=duration:stream=width,height,codec_type -of compact "$F"
ffmpeg -v error -y -i "$F" -vf "fps=1,scale=240:-1,tile=5x4" -frames:v 1 atm_cs.png
