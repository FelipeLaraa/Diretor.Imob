export PATH=$HOME/.local/bin:$PATH
uv tool install yt-dlp 2>&1 | tail -2
yt-dlp --version
