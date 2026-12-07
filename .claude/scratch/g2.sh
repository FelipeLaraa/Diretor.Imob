export PATH=$HOME/.local/bin:$PATH; E=$HOME/.local/share/editonny/engine
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch; tr -d "\r" < fr2.py > /tmp/fr2.py
for n in stand tour; do (cd $E && uv run python /tmp/fr2.py $n cut) 2>&1 | grep -v "^$" | tail -4; done
