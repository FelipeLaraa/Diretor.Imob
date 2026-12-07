p='/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch/fr2.py'; h=open(p,encoding='utf-8').read().replace('\r','')
import re
a=h.index('            if k == 0 and len(p["lines"]) == 1 or size >= 250:')
b=h.index('        js += f\'tl.to([{",".join(repr(x) for x in ids)}],{{z:110')
new='''            js += f'tl.set("#{lid}",{{opacity:1}},{st});document.querySelectorAll("#{lid} .ch").forEach((s,j)=>tl.fromTo(s,{{y:46,opacity:0,filter:"blur(10px)"}},{{y:0,opacity:1,filter:"blur(0px)",duration:.7,ease:"expo.out",immediateRender:false}},{st}+j*.03));'
'''
h=h[:a]+new+h[b:]
R=[('{{z:110,rotationX:5,duration:{p["hold"]:.2f},ease:"power1.out"}}','{{z:50,duration:{p["hold"]:.2f},ease:"sine.inOut"}}'),
('{{opacity:0,z:-300,rotationX:60,duration:.28,ease:"power3.in"}}','{{opacity:0,y:-30,filter:"blur(8px)",duration:.35,ease:"power2.in"}}'),
('{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.7)"}}','{{opacity:0,y:24,filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.55,ease:"expo.out"}}'),
('[1:v]format=yuva420p[p]','[1:v]format=yuva420p,split[pc][pa];[pa]alphaextract,tmix=frames=3,gblur=sigma=1.2[pm];[pc][pm]alphamerge[p]')]
for x,y in R:
    assert x in h, x[:50]; h=h.replace(x,y)
open(p,'w',encoding='utf-8').write(h); print('p7 ok')
