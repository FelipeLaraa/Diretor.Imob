S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd)
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r2
tr -d "\r" < "$S/r2v2_cut.sh" > $J/r2v2_cut.run.sh
bash $J/r2v2_cut.run.sh
export PATH="$HOME/.local/bin:$PATH"
ffprobe -v error -show_entries stream=codec_type,start_time,duration -of csv=p=0 $J/edit/cut.mp4 </dev/null
ffmpeg -hide_banner -i $J/edit/cut.mp4 -af silencedetect=n=-45dB:d=0.2 -f null - 2>&1 </dev/null | grep -E "silence_(start|end)" | sed 's/.*silence_/s_/' | tr '\n' ' '
