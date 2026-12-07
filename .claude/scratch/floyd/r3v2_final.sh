export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
R=$J/r3v2
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4
M=$HOME/.local/share/editonny/visuals/library/music/calm/calm-morning-coffee.mp3
mkdir -p $R/final /mnt/c/Users/Felipe/Downloads/Floyd
MIX="[1:a]atrim=0:18.13,asetpts=PTS-STARTPTS,highpass=f=80,lowpass=f=9000,loudnorm=I=-32:TP=-8:LRA=7,afade=t=in:d=0.6,afade=t=out:st=16.63:d=1.5[m];[0:a]aresample=48000[s];[m]aresample=48000[mm];[s][mm]amix=inputs=2:normalize=0:duration=first"
# 1a passada: mede a mistura
ffmpeg -y -v error -i $R/project/renders/v.mp4 -ss 8 -i $M -filter_complex "$MIX,aresample=48000[a]" -map "[a]" -t 18.13 $R/final/mix.wav </dev/null
ffmpeg -hide_banner -i $R/final/mix.wav -af loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 </dev/null | sed -n '/^{/,/^}/p' > $R/final/ln.json
cat $R/final/ln.json
g(){ grep "\"$1\"" $R/final/ln.json | sed 's/[^0-9.-]//g'; }
LN="loudnorm=I=-14:TP=-2.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.8:level=false"
ffmpeg -y -v error -i $R/project/renders/v.mp4 -i $R/final/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 28 -preset medium -af "$LN" -ar 48000 -c:a aac -b:a 160k -movflags +faststart -t 18.13 $R/final/Floyd-Reel3-Investidor.mp4 </dev/null || exit 1
cp $R/final/Floyd-Reel3-Investidor.mp4 $OUT
ls -la $OUT
ffmpeg -y -v error -i $OUT -vf "fps=2,scale=216:-1,tile=11x4" -frames:v 1 $R/contact-grande.jpg </dev/null
ffmpeg -y -v error -i $OUT -vf "fps=1,scale=180:-1,tile=10x2" -frames:v 1 $R/contact.jpg </dev/null
cp $R/contact-grande.jpg $O/r3v2contact-g.jpg
