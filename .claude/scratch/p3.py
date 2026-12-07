import glob
p=glob.glob('/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/fr2.py')[0]
h=open(p,encoding='utf-8').read().replace('\r','')
R=[('[("ATINHO DE", "gold", 150), ("R$ 800", "navy", 290)]','[("ATO DE", "gold", 150), ("R$ 800", "navy", 290)]'),
('("chama", 16.5, [("ME", "gold", 200), ("CHAMA", "navy", 280)], 2.6)','("chama", 16.5, [("ME", "gold", 200), ("CHAMA", "navy", 280), ("@NO DIRECT", "", 0)], 5.2)'),
('("chama", 52.8, [("ME", "gold", 200), ("CHAMA", "navy", 280)], 2.4)','("chama", 52.8, [("ME", "gold", 200), ("CHAMA", "navy", 280), ("@NO DIRECT", "", 0)], 3.0)'),
('phrases=[("fluxo", 4.8,','phrases=[("Olha", 0.1, [("OLHA O QUE", "gold", 140), ("ELE COMPROU", "navy", 190)], 2.4),\n            ("fluxo", 4.8,'),
('top:{y + 10}px;font-size:40px','top:{y + 45}px;font-size:46px'),
('Style: C,Oswald,92,','Style: C,Oswald,150,'),
]
for a,b in R:
    assert a in h, a[:50]; h=h.replace(a,b)
open(p,'w',encoding='utf-8').write(h); print('ok')
