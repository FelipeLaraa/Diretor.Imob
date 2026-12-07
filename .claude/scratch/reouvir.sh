export PATH="$HOME/.local/bin:$PATH"
cd $HOME/.local/share/editonny/engine && uv run python /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/reouvir.py 2>&1 | grep -v Warning | tail -12
