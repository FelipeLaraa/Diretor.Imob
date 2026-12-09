S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd)
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r2
tr -d "\r" < "$S/r2v2_build.sh" > $J/r2v2_build.run.sh
bash $J/r2v2_build.run.sh
