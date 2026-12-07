OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT </dev/null
# voz pura (cut.mp4): silencio > 0.3s
ffmpeg -hide_banner -i ~/Downloads/editonny/2026-11-12-floyd-jaguare/r3v2/edit/cut.mp4 -af silencedetect=n=-30dB:d=0.3 -f null - 2>&1 </dev/null | grep silence
