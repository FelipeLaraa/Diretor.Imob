export PATH="$HOME/.local/bin:$PATH"
ENGINE="$HOME/.local/share/editonny/engine"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
for n in 9395 9398; do
  D=$J/transcricao/IMG_$n; mkdir -p $D
  ffmpeg -y -v error -i $J/sdr/IMG_$n.mp4 -vn -ac 1 -ar 16000 $D/audio.wav
  (cd "$ENGINE" && uv run python helpers/transcribe.py $D/audio.wav --edit-dir $D --language auto --prompt "Minha Casa Minha Vida, Atmosfera Jaguaré, Vila Lobos, Jaguaré, Cury, corretor Floyd, Ian Gabriel" 2>&1 | tail -3)
done
find $J/transcricao -name "*.json"
