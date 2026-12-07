export PATH="$HOME/.local/bin:$PATH"
cd $HOME/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor/project
s=$(date +%s)
python3 build.py hf lint 2>&1 | tail -8
python3 build.py hf render --quality standard --output renders/v.mp4 2>&1 | tail -8
echo "render secs: $(( $(date +%s) - s ))"
