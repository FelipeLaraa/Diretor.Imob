find ~/.local/share/editonny ~/Downloads/editonny -maxdepth 6 \( -ipath "*music*" -o -ipath "*trilha*" -o -iname "*.mp3" \) -not -path "*/tts_raw/*" -not -path "*/.venv/*" 2>/dev/null | grep -v "/work/" | head -40
ls ~/Downloads/editonny/2026-11-16-matheus-corretor/assets/sfx/
