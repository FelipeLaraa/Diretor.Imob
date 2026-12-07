export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r3v2
cd $HOME/.local/share/editonny/engine
uv run python helpers/transcribe.py $J/edit/fala.mp4 --edit-dir $J/edit --language auto --prompt "Villa-Lobos, Marginal Pinheiros, Jaguaré, investimento, rentabilidade" 2>&1 | tail -2
python3 - <<PY
import json
d=json.load(open("$J/edit/transcripts/fala.json"))
print([(w["text"],round(w["start"],2),round(w["end"],2)) for w in d["words"]])
PY
ffprobe -v error -show_entries format=duration -of csv=p=0 $J/edit/fala.mp4 </dev/null
ffmpeg -hide_banner -i $J/edit/fala.mp4 -af silencedetect=n=-30dB:d=0.3 -f null - 2>&1 </dev/null | grep silence
