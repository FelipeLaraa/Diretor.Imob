export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; python3 p5.py; tr -d "\r" < fr2.py > /tmp/fr2.py
cd $E; for n in stand tour; do uv run python /tmp/fr2.py $n place 2>&1 | tail -1; uv run python /tmp/fr2.py $n final 2>&1 | grep -E "^ok|ERR" | tail -3; done
