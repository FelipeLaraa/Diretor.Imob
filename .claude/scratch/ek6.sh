O=~/Downloads/editonny/marcas/atmosfera-jaguare
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad
~/.art-kit/bin/python -I - <<PY
import pymupdf as f, collections
d=f.open("$SP/book/atmosfera.pdf"); C=collections.Counter()
for p in d:
  for dr in p.get_drawings():
    for k in ('fill','color'):
      c=dr.get(k)
      if c and len(c)==3:
        r,g,b=[int(x*255) for x in c]
        if r>180 and g>120 and b<90: C['#%02x%02x%02x'%(r,g,b)]+=1
print(C.most_common(5))
PY
