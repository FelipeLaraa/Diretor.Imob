OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4
ffmpeg -hide_banner -nostats -i $OUT -af ebur128=peak=true -f null - 2>&1 </dev/null | grep -E "I:|Peak:" | tail -2
ffmpeg -hide_banner -i $OUT -af silencedetect=n=-30dB:d=0.3 -f null - 2>&1 </dev/null | grep silence
ls -la $OUT
