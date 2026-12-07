export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor
OUT=/mnt/c/Users/Felipe/Downloads/Perdizes-Corretor-IA.mp4
mkdir -p $J/final
ffmpeg -y -v error -i $J/project/renders/v.mp4 -c:v libx264 -crf 28 -preset medium -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 160k -movflags +faststart -t 41.4 $J/final/Perdizes-Corretor-IA.mp4
cp $J/final/Perdizes-Corretor-IA.mp4 $OUT
ls -la $OUT
ffmpeg -hide_banner -i $OUT -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak|LRA"
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=180:-1,tile=10x6" -frames:v 1 $J/contact.jpg
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=270:-1,tile=7x6" -frames:v 1 $J/contact-grande.jpg
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
