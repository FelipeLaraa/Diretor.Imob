export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch)
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r3v2
P0=$HOME/Downloads/editonny/2026-11-09-juros-corretor/project
rm -rf $J/project; cp -r $P0 $J/project; rm -rf $J/project/renders/* $J/project/compositions/scenes/*.html $J/project/assets/cut.mp4
cp $S/serie/fonts/Oswald.ttf $S/serie/fonts/BarlowCondensed-Bold.ttf $J/project/assets/fonts/
ls $J/project/assets/fonts $J/project/assets/sfx
cd $HOME/.local/share/editonny/engine
s=$(date +%s)
uv run python helpers/transcribe.py $J/edit/fala.mp4 --edit-dir $J/edit --language auto --prompt "Villa-Lobos, Marginal Pinheiros, Jaguaré, investimento, rentabilidade" 2>&1 | tail -5
echo "whisper secs $(( $(date +%s) - s ))"
ls -R $J/edit
python3 - <<PY
import json
d=json.load(open("$J/edit/transcripts/fala.json"))
print([(w["text"],round(w["start"],2),round(w["end"],2)) for w in d["words"]])
PY
