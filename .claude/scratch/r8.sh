export PATH=$HOME/.local/bin:$PATH; S="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch"
tr -d "\r" < "$S/fr2.py" > /tmp/fr2.py; tr -d "\r" < "$S/v3.sh" > /tmp/v3.sh
cd $HOME/.local/share/editonny/engine; uv run python /tmp/fr2.py stand final 2>&1 | grep -E "^ok|ERR" | tail -3
bash /tmp/v3.sh; echo v3done
