export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine
cd $E; uv run python /tmp/fr2.py stand final 2>&1 | grep -E "^ok|ERR" | tail -2
S="/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch"; tr -d "\r" < "$S/v3.sh" > /tmp/v3.sh; bash /tmp/v3.sh; echo v3done
