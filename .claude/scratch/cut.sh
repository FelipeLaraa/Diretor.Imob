export PATH="$HOME/.local/bin:$PATH"

J="$HOME/Downloads/editonny/2026-11-05-teste-rapido/edit"; E="$HOME/.local/share/editonny/engine"
ffprobe -v error -show_entries format=duration -of csv=p=0 $J/cut.mp4
uv run --directory $E python helpers/transcribe.py $J/cut.mp4 --edit-dir $J --language pt --no-prompt --force 2>&1 | tail -1
ls $J/transcripts
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
ffmpeg -y -ss 5 -i $J/cut.mp4 -frames:v 1 -vf scale=360:-1 $O/cut5.jpg 2>/dev/null
