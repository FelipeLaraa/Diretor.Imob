export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r2
OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4
M=$HOME/.local/share/editonny/visuals/library/music/calm/calm-morning-coffee.mp3
mkdir -p $J/final /mnt/c/Users/Felipe/Downloads/Floyd
# trilha suave: -22 LUFS, fade in 0.6s / out 1.8s; SFX do render por cima; loudnorm final
ffmpeg -y -v error -i $J/project/renders/v.mp4 -ss 8 -i $M \
 -filter_complex "[1:a]atrim=0:19.5,asetpts=PTS-STARTPTS,highpass=f=80,lowpass=f=9000,loudnorm=I=-22:TP=-6:LRA=7,afade=t=in:d=0.6,afade=t=out:st=17.7:d=1.8[m];[0:a]aresample=48000[s];[m]aresample=48000[mm];[s][mm]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-2.5:LRA=11[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 28 -preset medium -ar 48000 -c:a aac -b:a 160k -movflags +faststart -t 19.5 $J/final/Floyd-Reel2-Tour.mp4 || exit 1
cp $J/final/Floyd-Reel2-Tour.mp4 $OUT
ls -la $OUT
ffmpeg -hide_banner -i $OUT -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak|LRA"
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=180:-1,tile=10x3" -frames:v 1 $J/contact.jpg
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=270:-1,tile=7x3" -frames:v 1 $J/contact-grande.jpg
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
W=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/987958c4-7862-42f1-9e85-cf4f45f41fde/scratchpad/w
cp $J/contact.jpg $W/r2_contact.jpg; cp $J/contact-grande.jpg $W/r2_contact-grande.jpg
