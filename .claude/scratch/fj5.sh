J=~/Downloads/editonny/2026-11-09-erros
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad
for s in 7.5 36 40 58.8; do ffmpeg -y -ss $s -i $J/project/renders/erros.mp4 -frames:v 1 -vf scale=540:-1 $SP/e_$s.jpg 2>/dev/null; done; ls $SP/e_*
