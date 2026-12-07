O=~/Downloads/editonny/marcas/atmosfera-jaguare
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad
~/.art-kit/bin/python -I - <<PY
import pymupdf as f
d=f.open("$SP/book/atmosfera.pdf");p=d[0];r=p.rect
c=f.Rect(r.width*.3,r.height*.15,r.width*.7,r.height*.85)
p.get_pixmap(dpi=300,clip=c).save("$O/logo_p1_300dpi.png")
p.get_pixmap(dpi=80,clip=c).save("$SP/logo_prev.png")
print(r)
PY
