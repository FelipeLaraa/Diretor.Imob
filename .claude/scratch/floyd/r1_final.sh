export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
R=$J/r1
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/987958c4-7862-42f1-9e85-cf4f45f41fde/scratchpad
OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel1-Principal.mp4
mkdir -p $R/final /mnt/c/Users/Felipe/Downloads/Floyd
ffmpeg -y -v error -i $R/project/renders/v.mp4 -c:v libx264 -crf 28 -preset medium -af "loudnorm=I=-14:TP=-1.6:LRA=11" -ar 48000 -c:a aac -b:a 160k -movflags +faststart -t 25.47 $R/final/Floyd-Reel1-Principal.mp4
cp $R/final/Floyd-Reel1-Principal.mp4 $OUT
ls -la $OUT
ffmpeg -hide_banner -i $OUT -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +I:|Peak:|LRA:" | tail -3
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=180:-1,tile=9x3" -frames:v 1 $R/contact.jpg
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=270:-1,tile=7x4" -frames:v 1 $R/contact-grande.jpg
cp $R/contact.jpg $O/r1contact.jpg; cp $R/contact-grande.jpg $O/r1contact-g.jpg
