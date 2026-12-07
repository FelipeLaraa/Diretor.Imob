O="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/mockup-juros-v2-frames"
V=/mnt/c/Users/Felipe/Downloads/decorado-tmp.mp4
ffprobe -v error -show_entries stream=width,height:format=duration -of csv=p=0 $V
for t in 8 20; do ffmpeg -loglevel error -y -ss $t -i $V -frames:v 1 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=360:640" -q:v 4 "$O/deco$t.jpg"; done
