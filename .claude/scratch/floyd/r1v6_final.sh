export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
R=$J/r1
OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel1-Principal.mp4
M=$HOME/.local/share/editonny/visuals/library/music/calm/calm-morning-coffee.mp3
DUR=22.9
mkdir -p $R/final
# trilha por baixo (-30 LUFS), fade in 0,6 / out 1,5, ducking com a voz do cut.mp4 como chave
MUS="[1:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,highpass=f=80,lowpass=f=9000,loudnorm=I=-23:TP=-8:LRA=7,afade=t=in:d=0.6,afade=t=out:st=21.4:d=1.5,aresample=48000[m0];[2:a]aresample=48000,aformat=channel_layouts=stereo[key];[m0][key]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=400:makeup=1[md]"
ffmpeg -y -v error -i $R/project/renders/v.mp4 -ss 8 -i $M -i $R/edit/cut.mp4 -filter_complex "$MUS;[0:a]aresample=48000,aformat=channel_layouts=stereo[s];[s][md]amix=inputs=2:normalize=0:duration=first[a]" -map "[a]" -t $DUR $R/final/mix.wav </dev/null || exit 1
ffmpeg -y -v error -i $R/project/renders/v.mp4 -ss 8 -i $M -i $R/edit/cut.mp4 -filter_complex "$MUS" -map "[md]" -t $DUR $R/final/music_ducked.wav </dev/null
GI=$(ffmpeg -hide_banner -i $R/final/mix.wav -af ebur128 -f null - 2>&1 </dev/null | grep -E "^ +I:" | tail -1 | sed "s/[^0-9.-]//g"); GAIN=$(awk "BEGIN{print -14-($GI)}"); echo "mix I=$GI gain=$GAIN"
LN="volume=${GAIN}dB,alimiter=limit=0.7:attack=3:release=60:level=false"
ffmpeg -y -v error -i $R/project/renders/v.mp4 -i $R/final/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 28 -preset medium -af "$LN" -ar 48000 -c:a aac -b:a 160k -movflags +faststart -t $DUR $R/final/Floyd-Reel1-Principal.mp4 </dev/null || exit 1
cp $R/final/Floyd-Reel1-Principal.mp4 $OUT
ls -la $OUT
ffmpeg -hide_banner -i $OUT -af ebur128=peak=true -f null - 2>&1 </dev/null | grep -E "^ +I:|Peak:|LRA:" | tail -3
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT </dev/null
echo "--- voz vs trilha 5-8s (com ganho final)"
for f in "$R/edit/cut.mp4" "$R/final/music_ducked.wav"; do
 ffmpeg -hide_banner -ss 5 -t 3 -i $f -vn -af "volume=${GAIN}dB,ebur128" -f null - 2>&1 </dev/null | grep -E "^ +I:" | tail -1
done
echo DONE
