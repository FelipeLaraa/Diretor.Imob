export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r3
OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Passos.mp4
mkdir -p $J/final /mnt/c/Users/Felipe/Downloads/Floyd
ffmpeg -y -v error -i $J/project/renders/v.mp4 -c:v libx264 -crf 28 -preset medium -af "loudnorm=I=-14:TP=-2.0:LRA=11" -ar 48000 -c:a aac -b:a 160k -movflags +faststart -t 25.1 $J/final/Floyd-Reel3-Passos.mp4
cp $J/final/Floyd-Reel3-Passos.mp4 $OUT
ls -la $OUT
ffmpeg -hide_banner -i $OUT -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak|LRA"
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=180:-1,tile=10x3" -frames:v 1 $J/contact.jpg
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=270:-1,tile=7x4" -frames:v 1 $J/contact-grande.jpg
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
W=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/987958c4-7862-42f1-9e85-cf4f45f41fde/scratchpad/w; cp $J/contact.jpg $W/r3_contact.jpg; cp $J/contact-grande.jpg $W/r3_contact-grande.jpg
