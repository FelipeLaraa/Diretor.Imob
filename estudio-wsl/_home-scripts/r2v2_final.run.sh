export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
R=$J/r2
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4
M=$HOME/.local/share/editonny/visuals/library/music/calm/calm-morning-coffee.mp3
DUR=15.5
mkdir -p $R/final /mnt/c/Users/Felipe/Downloads/Floyd
# trilha -20 LUFS sozinha, ducking sob a voz (sidechain: chave = voz do cut.mp4), SFX+voz do render por cima
MIX="[1:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,highpass=f=80,lowpass=f=9000,loudnorm=I=-21:TP=-6:LRA=7,afade=t=in:d=0.6,afade=t=out:st=14.0:d=1.5,aresample=48000,asplit=1[m0];[2:a]aresample=48000,aformat=channel_layouts=stereo[key];[m0][key]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=400:makeup=1[md];[0:a]aresample=48000,volume=0dB[s];[s][md]amix=inputs=2:normalize=0:duration=first"
ffmpeg -y -v error -i $R/project/renders/v.mp4 -ss 8 -i $M -i $R/edit/cut.mp4 -filter_complex "$MIX,aresample=48000[a]" -map "[a]" -t $DUR $R/final/mix.wav </dev/null || exit 1
GI=$(ffmpeg -hide_banner -i $R/final/mix.wav -af ebur128 -f null - 2>&1 </dev/null | grep -E "^ +I:" | tail -1 | sed "s/[^0-9.-]//g"); GAIN=$(awk "BEGIN{print -14-($GI)}"); echo "mix I=$GI gain=$GAIN"
LN="volume=${GAIN}dB,alimiter=limit=0.7:attack=3:release=60:level=false"
ffmpeg -y -v error -i $R/project/renders/v.mp4 -i $R/final/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 28 -preset medium -af "$LN" -ar 48000 -c:a aac -b:a 160k -movflags +faststart -t $DUR $R/final/Floyd-Reel2-Tour.mp4 </dev/null || exit 1
cp $R/final/Floyd-Reel2-Tour.mp4 $OUT
ls -la $OUT
ffmpeg -hide_banner -i $OUT -af ebur128=peak=true -f null - 2>&1 </dev/null | grep -E "^ +I:|Peak:|LRA:" | tail -3
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT </dev/null
# voz isolada vs trilha: RMS por trecho
ffmpeg -hide_banner -i $OUT -af "silencedetect=n=-30dB:d=0.3" -f null - 2>&1 </dev/null | grep silence | head
ffmpeg -y -v error -i $OUT -vf "fps=2,scale=216:-1,tile=8x4" -frames:v 1 $R/contact-grande.jpg </dev/null
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=180:-1,tile=8x2" -frames:v 1 $R/contact.jpg </dev/null
cp $R/contact-grande.jpg $O/r2v2contact-g.jpg
