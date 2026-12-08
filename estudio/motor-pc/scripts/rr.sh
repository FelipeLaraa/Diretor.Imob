export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r2
F=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4
for t in 0.3 0.5 1.0 12.6; do ffmpeg -y -v error -ss $t -i $F -frames:v 1 -vf scale=360:-1 $J/fr_$t.png </dev/null; done
ffmpeg -y -v error -i $J/fr_0.3.png -i $J/fr_0.5.png -i $J/fr_1.0.png -i $J/fr_12.6.png -filter_complex hstack=inputs=4 $J/r2_v3_check.png </dev/null
rm -f $J/fr_*.png
