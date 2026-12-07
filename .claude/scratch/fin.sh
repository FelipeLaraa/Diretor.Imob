HQ=/tmp/Cury-Premium-HQ.mp4; ls -la $HQ || exit 1
D=/mnt/c/Users/Felipe/Downloads
ffmpeg -y -i $HQ -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart $D/Cury-VilaLobos-PREMIUM.mp4 2>/dev/null
cp $HQ $D/Cury-VilaLobos-PREMIUM-HQ.mp4
ffmpeg -i $HQ -af loudnorm=print_format=summary -f null - 2>&1 | grep "Input Integrated"
ls -la $D/Cury-VilaLobos-PREMIUM*.mp4
