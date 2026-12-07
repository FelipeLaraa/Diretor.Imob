export PATH="$HOME/.local/bin:$PATH"
J="$HOME/Downloads/editonny/2026-11-05-teste-rapido"; E="$HOME/.local/share/editonny/engine"
uv run --directory $E python helpers/align_words.py $J/edit 2>&1 | tail -2
uv run --directory $E python helpers/captions.py --help 2>&1 | grep -E "^\s+--" | head -20
