import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "gen.py"), encoding="utf-8").read().replace("\r", "")
exec(src[:src.index("# ================= V1")])
J = os.path.expanduser("~/Downloads/editonny/2026-11-09-juros-corretor")
D = json.load(open(J + "/dur.json"))["dur"]
FONTS = """@font-face{font-family:Oswald;src:url("assets/fonts/Oswald.ttf") format("truetype");font-weight:200 700;font-display:block}
@font-face{font-family:Barlow;src:url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype");font-weight:700;font-display:block}
@font-face{font-family:Barlow;src:url("assets/fonts/BarlowCondensed-ExtraBold.ttf") format("truetype");font-weight:800;font-display:block}
.os{font-family:Oswald;font-weight:700;line-height:1;text-transform:uppercase}
.bc{font-family:Barlow;font-weight:800;line-height:1;text-transform:uppercase}
.strap{position:absolute;left:80px;top:236px;background:#0d1724;color:#fff;font-family:Barlow;font-weight:800;font-size:40px;letter-spacing:2px;padding:8px 18px;text-transform:uppercase;border-left:10px solid #3ec3f0}
.blk{position:absolute;display:flex;align-items:center;justify-content:center;overflow:hidden}
.tag{position:absolute;background:#ffc23a;color:#0d1724;font-family:Barlow;font-weight:800;font-size:50px;border-radius:999px;padding:8px 30px;white-space:nowrap;text-transform:uppercase}
</style>"""
H = []; JS = []
def add(x): H.append(x[0]); JS.append(x[1])
def strap(i, txt): return f'<div class="strap" id="{i}">{txt}</div>'
WIPE = lambda sel, t: f'tl.fromTo("{sel}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"}},{t});'

# 1) GANCHO — caption-news, Oswald
g = strap("a0", "Quem cobra menos?") + '''
 <div class="bc" id="a1l" style="position:absolute;left:80px;top:318px;font-size:38px;color:#fff;background:#e5484d;padding:4px 14px">BANCO</div>
 <div class="blk os" id="a1" style="left:80px;top:366px;width:440px;height:230px;background:#e5484d;color:#fff;font-size:190px">12%</div>
 <div class="bc" id="a2l" style="position:absolute;left:560px;top:318px;font-size:38px;color:#0d1724;background:#ffc23a;padding:4px 14px">AQUI</div>
 <div class="blk os" id="a2" style="left:560px;top:366px;width:440px;height:230px;background:#ffc23a;color:#0d1724;font-size:190px">4%</div>'''
add(grp("a", 0, 7.6, g, WIPE("#a0", 0.1) + WIPE("#a1l", 1.4) + WIPE("#a1", 1.5) + WIPE("#a2l", 6.4) + WIPE("#a2", 6.5)))

# 2) BARRAS HORIZONTAIS — Oswald (numero fora da barra)
b = strap("b0", "Juros ao ano") + '''
 <div class="bc" style="position:absolute;left:80px;top:330px;font-size:40px;color:#fff">BANCO · FINANCIAMENTO COMUM</div>
 <div id="b1" style="position:absolute;left:80px;top:380px;width:700px;height:90px;background:#e5484d;transform-origin:0 50%"></div>
 <div class="os" id="b1n" style="position:absolute;left:800px;top:378px;font-size:96px;color:#fff">12%</div>
 <div class="bc" style="position:absolute;left:80px;top:510px;font-size:40px;color:#fff">CAIXA · MINHA CASA MINHA VIDA</div>
 <div id="b2" style="position:absolute;left:80px;top:560px;width:233px;height:90px;background:#3ec3f0;transform-origin:0 50%"></div>
 <div class="os" id="b2n" style="position:absolute;left:333px;top:558px;font-size:96px;color:#3ec3f0">~4%</div>
 <div class="tag" id="b3" style="left:80px;top:690px;font-size:40px">pra quem ganha até 6 salários</div>'''
add(grp("b", 7.6, 23.4, b, WIPE("#b0", 9.6) + 'tl.set(["#b1","#b1n","#b2","#b2n","#b3"],{opacity:0},0); tl.to("#b1",{opacity:1,duration:0.01},12.5); tl.from("#b1",{scaleX:0,duration:0.7,ease:"power3.out"},12.5); tl.to("#b1n",{opacity:1,duration:0.3},13.0); tl.to("#b2",{opacity:1,duration:0.01},18.9); tl.from("#b2",{scaleX:0,duration:0.6,ease:"power3.out"},18.9); tl.to("#b2n",{opacity:1,duration:0.3},19.3); tl.to("#b3",{opacity:1,duration:0.01},20.9); tl.from("#b3",{scale:0,duration:0.35,ease:"back.out(2.4)"},20.9);'))

# 3) CARIMBO — Barlow Condensed
s = '''<div id="c1" style="position:absolute;left:160px;top:320px;width:760px;height:330px;transform:rotate(-4deg)">
  <div style="position:absolute;inset:0;border:12px solid #ffc23a;border-radius:26px;background:#0d1724"></div>
  <div class="bc" style="position:absolute;left:0;top:20px;width:760px;text-align:center;font-size:200px;color:#ffc23a">1/3</div>
  <div class="bc" style="position:absolute;left:0;top:225px;width:760px;text-align:center;font-size:62px;color:#fff">DO JURO DO BANCO</div></div>'''
add(grp("c", 23.4, 28.8, s, 'tl.fromTo("#c1",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.in"},23.45);'))

# 4) PARCELA — Oswald
p = strap("d0", "Isso muda tudo na") + '''
 <div class="blk os" id="d1" style="left:140px;top:320px;width:800px;height:210px;background:#1d6fd6;color:#fff;font-size:170px">PARCELA</div>
 <svg id="d2" width="140" height="170" viewBox="0 0 160 200" style="position:absolute;left:470px;top:560px"><path d="M80 10 V160 M20 110 L80 175 L140 110" fill="none" stroke="#ffc23a" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
add(grp("d", 28.8, 34.5, p, WIPE("#d0", 28.85) + WIPE("#d1", 30.4) + 'tl.from("#d2",{y:-80,opacity:0,duration:0.4,ease:"bounce.out"},31.7); tl.to("#d2",{y:30,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut"},32.2);'))

# 5) TOUR — etiquetas Barlow Condensed
tags = [("cozinha", 36.7), ("varanda pro verde", 37.6), ("quarto com beliche", 40.6), ("academia", 42.6), ("piscina", 43.4), ("pet place", 44.3)]
pos = [(80, 330), (380, 330), (80, 430), (560, 430), (80, 530), (350, 530)]
t = strap("e0", "O que esse juro menor te dá") + "".join(f'<div class="tag" id="e{k+1}" style="left:{x}px;top:{y}px">{tx}</div>' for k, ((tx, _), (x, y)) in enumerate(zip(tags, pos)))
add(grp("e", 34.5, 45.1, t, WIPE("#e0", 35.2) + "".join(f'pop("#e{k+1}",{tt});' for k, (_, tt) in enumerate(tags))))

# 6) TRANSIT MAP — Barlow
st = [("ATMOSFERA", None, 120, 45.2), ("UNIP", "3 MIN", 400, 45.5), ("USP", "5 MIN", 660, 45.9), ("PARQUE V-LOBOS", "9 MIN", 930, 46.5)]
m = strap("f0", "Tudo perto") + '<svg width="1080" height="800" style="position:absolute;left:0;top:0"><line id="fl" x1="120" y1="470" x2="930" y2="470" stroke="#3ec3f0" stroke-width="22" stroke-linecap="round" stroke-dasharray="820" stroke-dashoffset="820"/></svg>'
mj = WIPE("#f0", 45.15) + 'tl.to("#fl",{attr:{"stroke-dashoffset":0},duration:1.4,ease:"power1.inOut"},45.2);'
for k, (nm, mi, x, tt) in enumerate(st):
    big_ = k == 0
    m += f'<div id="fs{k}" style="position:absolute;left:{x-(34 if big_ else 24)}px;top:{470-(34 if big_ else 24)}px;width:{68 if big_ else 48}px;height:{68 if big_ else 48}px;border-radius:50%;background:#fff;border:{12 if big_ else 10}px solid {"#ffc23a" if big_ else "#3ec3f0"};box-sizing:border-box"></div>'
    m += f'<div class="bc" id="fn{k}" style="position:absolute;left:{x-150}px;top:{390 if k%2 else 520}px;width:300px;text-align:center;font-size:{44 if big_ else 40}px;color:{"#ffc23a" if big_ else "#fff"}">{nm}</div>'
    if mi: m += f'<div class="os" id="fm{k}" style="position:absolute;left:{x-150}px;top:{520 if k%2 else 340}px;width:300px;text-align:center;font-size:56px;color:#3ec3f0">{mi}</div>'
    mj += f'tl.from("#fs{k}",{{scale:0,duration:0.3,ease:"back.out(3)"}},{tt}); tl.from("#fn{k}",{{opacity:0,y:20,duration:0.25}},{tt}+0.1);' + (f'tl.from("#fm{k}",{{opacity:0,y:20,duration:0.25}},{tt}+0.15);' if mi else "")
add(grp("f", 45.1, 48.5, m, mj))

# 7) VENDAS + CALENDARIO DELICADO + CHAVE FLUTUANDO NO HORIZONTE
key = '''<svg id="g4" width="300" height="140" viewBox="0 0 300 140" style="position:absolute;left:390px;top:470px;filter:drop-shadow(0 0 22px rgba(255,194,58,.85))">
  <circle cx="60" cy="70" r="44" fill="none" stroke="#ffc23a" stroke-width="20"/><rect x="100" y="60" width="185" height="20" rx="10" fill="#ffc23a"/>
  <rect x="245" y="60" width="18" height="48" rx="4" fill="#ffc23a"/><rect x="210" y="60" width="18" height="36" rx="4" fill="#ffc23a"/></svg>'''
cal = '''<div id="g2" style="position:absolute;left:400px;top:330px;width:280px;height:190px;border-radius:22px;background:rgba(255,255,255,.96);overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.35)">
  <div style="height:22px;background:#e5484d"></div>
  <div class="os" id="g2a" style="position:absolute;left:0;top:58px;width:280px;text-align:center;font-size:92px;color:#0d1724">DEZ/26</div>
  <div class="os" id="g2b" style="position:absolute;left:0;top:58px;width:280px;text-align:center;font-size:92px;color:#1d6fd6">JAN/27</div></div>'''
hz = '<div id="g3" style="position:absolute;left:90px;top:640px;width:900px;height:6px;border-radius:3px;background:linear-gradient(90deg,rgba(255,194,58,0),#ffc23a,rgba(255,194,58,0))"></div><div id="g5" style="position:absolute;left:190px;top:330px;width:700px;height:400px;background:radial-gradient(ellipse at 50% 70%,rgba(255,214,120,.28),rgba(255,214,120,0) 65%)"></div>'
gj = (WIPE("#g0", 48.65) + 'tl.set(["#g2b","#g3","#g4","#g5"],{opacity:0},0);'
      'tl.fromTo("#g2",{opacity:0,y:30},{opacity:1,y:0,duration:0.5,ease:"power2.out"},51.5);'
      'tl.to("#g2a",{rotationX:90,opacity:0,duration:0.3},53.5); tl.to("#g2b",{opacity:1,duration:0.01},53.8); tl.from("#g2b",{rotationX:-90,duration:0.3},53.8);'
      'tl.to("#g2",{opacity:0,y:-30,duration:0.4},54.6);'
      'tl.to(["#g3","#g5"],{opacity:1,duration:0.6},54.7); tl.fromTo("#g3",{scaleX:0.2},{scaleX:1,duration:1.0,ease:"power2.out",immediateRender:false},54.7);'
      'tl.to("#g4",{opacity:1,duration:0.5},54.85); tl.fromTo("#g4",{y:120,rotation:-12,scale:0.8},{y:-110,rotation:6,scale:1,duration:1.8,ease:"sine.out",immediateRender:false},54.85);'
      'tl.to("#g4",{y:-130,rotation:-2,duration:0.6,yoyo:true,repeat:1,ease:"sine.inOut"},56.65);')
add(grp("g", 48.5, 56.6, strap("g0", "Vendas abertas") + hz + cal + key, gj))

# 8) CTA — Oswald (60px mais alto)
c = '''<div class="os" id="h1" style="position:absolute;left:0;top:240px;width:1080px;text-align:center;font-size:96px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">COMENTA</div>
 <div class="blk os" id="h2" style="left:140px;top:350px;width:800px;height:160px;background:#1d6fd6;color:#fff;font-size:120px;border-radius:24px">ATMOSFERA</div>
 <div class="bc" id="h3" style="position:absolute;left:60px;top:530px;width:960px;text-align:center;font-size:46px;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.7)">e garanta sua simulação antes do fim do ano</div>'''
add(grp("h", 56.6, D + 0.2, c, 'tl.from("#h1",{y:-60,opacity:0,duration:0.35,ease:"back.out(2)"},56.75);' + WIPE("#h2", 57.1) + 'tl.to("#h2",{scale:1.05,duration:0.35,yoyo:true,repeat:5,ease:"sine.inOut"},57.6); tl.from("#h3",{opacity:0,y:30,duration:0.3},57.7);'))

h = page("ju2", D, "".join(H), "".join(JS), [], [], 0)
h = h.replace("</style>", FONTS, 1).replace('"__AMP__"', '""')
out = os.path.join(HERE, "ju2.html"); open(out, "w", encoding="utf-8").write(h)
J2 = "".join(JS); snd = []
for a in re.findall(r'show\("#\w+", ([\d.]+),', J2):
    if float(a) > 0.5: snd.append(dict(file="assets/sfx/fast-whoosh.wav", at=float(a), db=-22))
for a in re.findall(r'pop\("#\w+",([\d.]+)\)', J2): snd.append(dict(file="assets/sfx/pop.wav", at=float(a) + 0.2, db=-24))
snd += [dict(file="assets/sfx/dull-thud.wav", at=23.75, db=-18), dict(file="assets/sfx/tick.wav", at=12.6, db=-24), dict(file="assets/sfx/tick.wav", at=19.0, db=-24),
        dict(file="assets/sfx/pop.wav", at=1.6, db=-24), dict(file="assets/sfx/pop.wav", at=6.6, db=-24), dict(file="assets/sfx/coin.wav", at=31.8, db=-22),
        dict(file="assets/sfx/notification-ding.wav", at=55.0, db=-20), dict(file="assets/sfx/notification-ding.wav", at=57.3, db=-18)]
json.dump([x for x in snd if x["at"] < D - 0.3], open(out.replace(".html", ".sfx.json"), "w"))
print("ok", D, len(h))
