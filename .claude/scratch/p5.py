import glob
p=glob.glob('/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/fr2.py')[0]
h=open(p,encoding='utf-8').read().replace('\r','')
a='''            if txt.startswith("@"):
                html +='''
b='''            if txt.startswith("@"):
                p["ly"] = y + 70; continue
                html +='''
assert a in h; h=h.replace(a,b)
a='''    for c in items:'''
b='''    out.insert(out.index("[Events]") - 1, "Style: L,Barlow Condensed ExtraBold,60,&H0038220D,&H0038220D,&H003DB3F2,&H003DB3F2,-1,0,0,0,100,100,4,0,3,14,0,5,40,40,0,1")
    for p in plan:
        for txt, col, size in p["lines"]:
            if txt.startswith("@") and "ly" in p:
                out.append(f"Dialogue: 1,{ts(p['t'] + 0.6)},{ts(min(p['t'] + p['hold'], D))},L,,0,0,0,,{{\\pos(540,{p['ly']})\\fad(120,150)}}{txt[1:]}")
    for c in items:'''
assert a in h; h=h.replace(a,b)
open(p,'w',encoding='utf-8').write(h); print('ok')
