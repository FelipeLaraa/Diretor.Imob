export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; tr -d "\r" < fr2.py > /tmp/fr2.py
cd $E; uv run python /tmp/fr2.py stand place 2>&1 | tail -8
uv run python /tmp/fr2.py stand final 2>&1 | tail -3
uv run python /tmp/fr2.py tour cut 2>&1 | tail -2
uv run python /tmp/fr2.py tour place 2>&1 | tail -9
uv run python /tmp/fr2.py tour final 2>&1 | tail -3
