cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/skills/diretor-de-arte && tr -d "\r" < extract_kit.py > /tmp/ek.py
P=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad/book/atmosfera.pdf
O=~/Downloads/editonny/marcas/atmosfera-jaguare
SECONDS=0; ~/.art-kit/bin/python -I /tmp/ek.py "$P" $O > /tmp/ek.out 2>&1; echo "rc=$? t=${SECONDS}s"
grep -v "font skip" /tmp/ek.out | head -60; grep -c "font skip" /tmp/ek.out
ls $O/fontes; ls $O/imagens | wc -l; ls $O/paginas | wc -l
