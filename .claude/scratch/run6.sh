export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine; S="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch"
python3 "$S/p6.py" || exit 1
cd /tmp && uv run --no-project --with pillow python "$S/card.py"
tr -d "\r" < "$S/fr2.py" > /tmp/fr2.py; cd $E
uv run python /tmp/fr2.py tour place 2>&1 | grep -E "35|ERR"; uv run python /tmp/fr2.py tour final 2>&1 | grep -E "^ok|ERR|Error" | tail -3
grep -i "ato" ~/Downloads/editonny/2026-11-18-floyd-r2/tour/cap.ass | head -3
