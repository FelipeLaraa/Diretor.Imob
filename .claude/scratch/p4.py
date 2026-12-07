import glob
p=glob.glob('/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/fr2.py')[0]
h=open(p,encoding='utf-8').read().replace('\r','')
R=[('("ELE COMPROU", "navy", 190)','("ELE COMPROU", "navy", 150)'),
('top:{y + 45}px;font-size:46px','top:{y + 110}px;font-size:46px')]
for a,b in R:
    assert a in h, a; h=h.replace(a,b)
open(p,'w',encoding='utf-8').write(h); print('ok')
