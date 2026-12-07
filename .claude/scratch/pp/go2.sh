cd "$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/pp)"
bash /tmp/w.sh build.sh 2>&1 | tail -2
bash /tmp/w.sh render.sh 2>&1 | tail -2
bash /tmp/w.sh final.sh 2>&1 | tail -6
bash /tmp/w.sh frames.sh
ffmpeg -hide_banner -i /mnt/c/Users/Felipe/Downloads/Perdizes-Corretor-IA.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:"|tail -1
echo ALLDONE2
