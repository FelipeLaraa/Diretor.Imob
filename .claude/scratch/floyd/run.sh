tr -d "\r" < "$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd)/$1" > /tmp/_r1run.sh; shift; bash /tmp/_r1run.sh "$@"
