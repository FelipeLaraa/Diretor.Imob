p='sc3.py'; h=open(p,encoding='utf-8').read()
R=[('id="a1" style="left:80px;top:300px;width:600px;height:220px;background:#e5484d;color:#fff;font-size:190px">3 ERROS','id="a1" style="left:80px;top:310px;width:780px;height:220px;background:#e5484d;color:#fff;font-size:170px;white-space:nowrap">3 ERROS'),
('<div style="position:absolute;left:80px;top:610px;width:920px;height:70px;background:#1d3b5c;border-radius:35px;overflow:hidden">','<div id="ctr" style="position:absolute;left:80px;top:610px;width:920px;height:70px;background:#1d3b5c;border-radius:35px;overflow:hidden">'),
('tl.set(["#cf","#cn"],{opacity:0},0); tl.to(["#cf","#cn"],{opacity:1,duration:0.01},26.6);','tl.set(["#cf","#cn","#ctr"],{opacity:0},0); tl.to(["#cf","#cn","#ctr"],{opacity:1,duration:0.01},26.6);'),
('("PARQUE V-LOBOS", "9 MIN", 38.8)','("VILLA-LOBOS", "9 MIN", 38.8)'),
('{{rotationX:90}},{{rotationX:0,duration:0.3}},{t});','{{rotationX:90}},{{rotationX:0,duration:0.3,immediateRender:false}},{t});'),
('<div id="h{k}" style=','<div id="hb{k}" style='),
('tl.from("#h{k}",{{scale:0','tl.from("#hb{k}",{{scale:0'),
('def stamp(i, top_txt, sub, t, w=760, fs=170):','def stamp(i, top_txt, sub, t, w=760, fs=170, sfs=52):'),
('text-align:center;font-size:52px;color:#fff">{sub}','text-align:center;font-size:{sfs}px;color:#fff">{sub}'),
('stamp("g3", "TROCA,", "não soma", T["tns"], 700, 170)','stamp("g3", "TROCA,", "NÃO SOMA", T["tns"], 700, 150, 80)'),
]
for a,b in R:
    assert a in h, a[:50]; h=h.replace(a,b)
open(p,'w',encoding='utf-8').write(h); print('ok')
