S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie); tr -d "" < "$S/jcutg.py" > /tmp/jcg.py
for n in erros umdia surpresas; do echo "##### $n"; python3 /tmp/jcg.py $n; done
