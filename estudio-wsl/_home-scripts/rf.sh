S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd)
tr -d "\r" < "$S/r2v2_final.sh" > ~/r2v2_final.run.sh
bash ~/r2v2_final.run.sh
export PATH="$HOME/.local/bin:$PATH"
F=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4
for t in 1 2 3.5 6 9 11 12.3 13 13.5 14.3 15.2; do printf "$t: "; ffmpeg -hide_banner -ss $t -t 0.5 -i $F -af volumedetect -f null - 2>&1 </dev/null | grep -E "mean_volume|max_volume" | sed 's/.*: //' | tr '\n' ' '; echo; done
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r2
cat $J/final/ln.json | grep -E "input_i|normalization|output_i"
for f in $J/final/mix.wav $F; do echo == $f; for t in 2.5 9 10 13.6 14.2; do printf "$t: "; ffmpeg -hide_banner -ss $t -t 0.6 -i $f -af "ebur128" -f null - 2>&1 </dev/null | grep -E "^ +I:" | tail -1; done; done
