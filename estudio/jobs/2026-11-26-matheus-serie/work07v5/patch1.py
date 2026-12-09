import re
p='ov/scene.js'
s=open(p,encoding='utf8').read()
def R(a,b,cnt=1):
    global s
    assert a in s, a
    s=s.replace(a,b) if cnt==0 else s.replace(a,b,cnt)
# camera
cam=s[s.index("add(0,950,1500"):s.index("const SKT")]
newcam="add(0,950,1440,.84,8,0,540,AY);add(F(8)-.3,950,1440,.84,8,0,540,AY);add(F(8)+.7,1150,1440,.84,8,0,540,AY);add(F(9)+.1,1300,1440,.84,8,0,540,AY);add(F(10)+.4,1250,1440,.84,8,0,540,AY);add(T14-.65,1250,1440,.84,8,0,540,AY);add(T14+.15,1300,1930,.9,0,0,540,AY);add(70,1300,1930,.9,0,0,540,AY);\n"
s=s.replace(cam,newcam)
R("const SKT=[[0,350],[F(8)+.2,350]","const SKT=[[0,420],[F(8)+.2,420]")
R("pop('qm',wt(2,'estranho'),350,1355","pop('qm',wt(2,'estranho'),420,1355")
R("pop('tagInf',wt(2,'inflacao'),470,1215","pop('tagInf',wt(2,'inflacao'),575,1215")
R("[['arroz',1130],['leite',1320],['gas',1510]]","[['arroz',1110],['leite',1290],['gas',1470]]")
R("const k=lerp(.55,1.0,k0)+.1*k1;","const k=lerp(.5,.8,k0)+.2*k1;")
R("translate(1700,1350) scale(.6)","translate(1700,1350) scale(.6)")
R("pop('plc',wt(9,'endereco'),1745,1700,.8","pop('plc',wt(9,'endereco'),1700,1700,.8")
R("pop('tag800',wt(10,'oitocentos'),1180,1305","pop('tag800',wt(10,'oitocentos'),1150,1305")
R("pop('tagE',wt(10,'oitocentos')+.5,1180,1400","pop('tagE',wt(10,'oitocentos')+.5,1150,1400")
# card grow
R("const popS=(el,t0,dur=.3)=>{const p=pr(t,t0,t0+dur);el.style.opacity=t<t0?0:1;el.style.transform=`scale(${Math.max(.001,bo(p))})`};",
"""const popS=(el,t0,dur=.3)=>{const p=pr(t,t0,t0+dur);el.style.opacity=t<t0?0:1;el.style.transform=`scale(${Math.max(.001,bo(p))})`};
const grow=(el,t0,dur=.3)=>{if(el._h==null){el._h=el.offsetHeight}const p=pr(t,t0,t0+dur);el.style.opacity=t<t0?0:1;el.style.height=(el._h*eo(Math.min(1,p*1.0)))+'px';el.style.transform=`scale(${Math.max(.001,bo(p))})`};""")
for a in ["s2n","s3n","s4n","s5n","s10n","s11n","s13n"]:
    s=re.sub(r"popS\(\$\('%s'\)"%a,"grow($('%s')"%a,s)
for a in ["c6a","c6b","c6c","c9a","c9b","c9c"]:
    s=re.sub(r"popS\(\$\('%s'\)"%a,"grow($('%s')"%a,s)
s=s.replace("popS($('s12b')","grow($('s12b')")
open(p,'w',encoding='utf8').write(s)
h=open('ov/head.html',encoding='utf8').read()
def H(a,b):
    global h
    assert a in h,a
    h=h.replace(a,b)
H('id="s3n" style="font-size:210px"','id="s3n" style="font-size:186px"')
H('<div class="os es tx" style="font-size:150px">COMPRA</div><div class="os tm tx" id="s5n" style="font-size:150px;margin-top:4px">MENOS</div>','<div class="os es tx" style="font-size:128px">COMPRA</div><div class="os tm tx" id="s5n" style="font-size:136px;margin-top:4px">MENOS</div>')
H('style="font-size:58px;margin-bottom:6px">NO MERCADO','style="font-size:50px;margin-bottom:8px">NO MERCADO')
H('style="font-size:50px;margin-bottom:10px">O APARTAMENTO FAZ O','style="font-size:46px;margin-bottom:6px;line-height:1">O APARTAMENTO FAZ O')
H('id="s10n" style="font-size:230px"','id="s10n" style="font-size:200px"')
H('<div class="bc2 tx" style="font-size:58px;margin-bottom:6px">ENTRADA</div>','<div class="os es tx" style="font-size:96px;margin-bottom:6px">ENTRADA</div>')
H('id="s11n" style="font-size:96px;margin-top:10px"','id="s11n" style="font-size:84px;margin-top:8px"')
H('height:170px"><div class="cell" style="height:50px"></div><div class="cell" style="height:80px"></div><div class="cell" style="height:110px"></div><div class="cell" style="height:140px"></div><div class="cell" style="height:170px"></div>','height:130px"><div class="cell" style="height:40px"></div><div class="cell" style="height:62px"></div><div class="cell" style="height:86px"></div><div class="cell" style="height:108px"></div><div class="cell" style="height:130px"></div>')
H('<div class="os tm tx" id="s2n" style="font-size:176px">INFLAÇÃO</div>','<div class="os tm tx" id="s2n" style="font-size:160px">INFLAÇÃO</div>')
H('style="font-size:56px;margin-bottom:16px">PARECE ESTRANHO?','style="font-size:76px;margin-bottom:14px">PARECE ESTRANHO?')
H('id="s13n" style="font-size:176px;margin-top:6px"','id="s13n" style="font-size:170px;margin-top:6px"')
open('ov/head.html','w',encoding='utf8').write(h)
print('ok')
