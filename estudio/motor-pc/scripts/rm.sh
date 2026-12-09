export PATH="$HOME/.local/bin:$PATH"
F=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4
ffmpeg -hide_banner -i $F -af ebur128=peak=true -f null - 2>&1 </dev/null | tail -14
