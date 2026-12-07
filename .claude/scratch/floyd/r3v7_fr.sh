OUT=/mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
i=0; for t in 10.0 11.8 12.4 12.45 16.63 16.7; do ffmpeg -y -v error -ss $t -i $OUT -frames:v 1 -vf scale=360:-1 $O/q$i.png </dev/null; i=$((i+1)); done
ffmpeg -y -v error -i $O/q0.png -i $O/q1.png -i $O/q2.png -i $O/q3.png -i $O/q4.png -i $O/q5.png -filter_complex "[0][1][2][3][4][5]hstack=inputs=6" $O/q_all.png </dev/null
