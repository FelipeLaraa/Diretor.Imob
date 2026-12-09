ps aux | grep -E 'render.js|ffmpeg|chrome-headless|audio2|mt_pipe' | grep -v grep | wc -l
ls ~/Downloads/editonny/2026-11-26-matheus-serie/work07/frames 2>/dev/null | wc -l
ls -la ~/Downloads/editonny/2026-11-26-matheus-serie/*.mp4 | awk '{print $5, $9}'
