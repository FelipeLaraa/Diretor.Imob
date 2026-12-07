export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
cp -n $J/r3v2/edit/transcripts/fala.json $J/r3v2/edit/transcripts/fala_v4.json
grep -n -i "reel 3" -A40 $J/handoff/4-revisor.md | head -70
cd $HOME/.local/share/editonny/engine
uv run python helpers/transcribe.py $J/r3v2/edit/fala.mp4 --edit-dir $J/r3v2/edit --language auto --prompt "Villa-Lobos, Marginal Pinheiros, Jaguaré, R\$ 800, formalizar, investimento, rentabilidade" 2>&1 | tail -1
python3 - <<PY
import json
d=json.load(open("$J/r3v2/edit/transcripts/fala.json"))
print([(w["text"],round(w["start"],2),round(w["end"],2)) for w in d["words"][-18:]])
PY
ffprobe -v error -show_entries format=duration:stream=nb_frames,codec_type -of csv=p=0 $J/r3v2/edit/fala.mp4 </dev/null
ffmpeg -hide_banner -i $J/r3v2/edit/fala.mp4 -af silencedetect=n=-30dB:d=0.3 -f null - 2>&1 </dev/null | grep silence
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
ffmpeg -y -v error -ss 9.5 -t 8 -i $J/r3v2/edit/fala.mp4 -vf "fps=1,scale=180:-1,tile=8x1" -frames:v 1 $O/fala6.jpg </dev/null
