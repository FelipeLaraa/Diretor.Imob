export PATH="$HOME/.local/bin:$PATH"
cd $HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r3v2/project
s=$(date +%s)
python3 build.py hf render --quality standard --output renders/v.mp4 2>&1 | tail -6
echo "render secs: $(( $(date +%s) - s ))"
ls -la renders
