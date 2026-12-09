p='ov/scene.js'
s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b,1)
R("sy:1655,k0:.55,k1:1.0,crane:true","sy:1655,k0:.55,k1:1.0,crane:false")
R("const cr=$('crane0');cr.style.opacity=(t<F(10)+.8?0:1)*(1-pr(t,F(12)+.9,F(12)+1.3));","")
R("F(11)+.9,F(11)+1.2,-3);","F(11)+.1,F(11)+.4,-3);")
R("F(11)+.9,F(11)+1.2,2);","F(11)+.1,F(11)+.4,2);")
R("scale(${Math.max(.02,eo(p))},1)`)}","scale(${Math.max(.02,eo(p))*1.25},${1.25*Math.max(.02,eo(p))})`)}")
open(p,'w',encoding='utf8').write(s)
h=open('ov/head.html',encoding='utf8').read()
def H(a,b):
    global h
    assert a in h,a
    h=h.replace(a,b,1)
H('id="s10n" style="font-size:200px"','id="s10n" style="font-size:168px"')
H('style="font-size:96px;margin-bottom:6px">ENTRADA','style="font-size:84px;margin-bottom:4px">ENTRADA')
H('style="font-size:46px;margin-bottom:6px;line-height:1">O APARTAMENTO FAZ O','style="font-size:44px;margin-bottom:16px;line-height:1">O APARTAMENTO FAZ O')
open('ov/head.html','w',encoding='utf8').write(h)
