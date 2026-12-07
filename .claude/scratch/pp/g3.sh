O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/0d3ff0cc-8c2b-4bd3-8171-3d586376927b/scratchpad
V=/mnt/c/Users/Felipe/Downloads/Perdizes-Corretor-IA.mp4
cp ~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor/contact-grande.jpg $O/cg.jpg
i=0; for t in 1.5 4.5 7.6 9.5 13.0 15.5 18.5 22.3 24.3 25.5 26.6 28.5 32.5 34.5 36.5 39.5; do i=$((i+1)); ffmpeg -y -v error -ss $t -i $V -frames:v 1 -vf scale=360:-1 /tmp/f$(printf %02d $i).png; done
ffmpeg -y -v error -i /tmp/f%02d.png -vf tile=8x2 -frames:v 1 $O/g3.jpg
