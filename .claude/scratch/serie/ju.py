import os, re, json
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen.py"), encoding="utf-8").read().replace("\r", "")
exec(src[:src.index("# ================= V1")])
J = os.path.expanduser("~/Downloads/editonny/2026-11-09-juros-corretor")
D = json.load(open(J + "/dur.json"))["dur"]
H = []; JS = []
def add(x): H.append(x[0]); JS.append(x[1])
T = 'position:absolute;left:80px;width:920px;text-align:center;'
def sub(i, top, txt, col="#3ec3f0", fs=44):
    return f'<div id="{i}" style="{T}top:{top}px;font-family:Montserrat;font-weight:800;font-size:{fs}px;letter-spacing:4px;color:{col};text-shadow:0 4px 18px rgba(0,0,0,.7)">{txt}</div>'

# 1) GANCHO (rosto em tela cheia) — tipografia: o numero e a mensagem
duel = sub("g1t", 230, "QUEM COBRA MENOS?") + '''
  <div class="a-big" id="g1a" style="left:80px;top:310px;width:440px;font-size:210px;color:#e5484d">12%</div>
  <div class="a-big" id="g1b" style="left:560px;top:310px;width:440px;font-size:210px;color:#33d17a">4%</div>
  <div class="a-lbl" id="g1al" style="left:80px;top:560px;width:440px;font-size:36px;color:#fff">BANCO</div>
  <div class="a-lbl" id="g1bl" style="left:560px;top:560px;width:440px;font-size:36px;color:#fff">AQUI</div>'''
add(grp("g1", 0, 7.6, duel, 'tl.from("#g1t",{y:-40,opacity:0,duration:0.3},0.1); tl.from(["#g1a","#g1al"],{scale:0,opacity:0,duration:0.4,ease:"back.out(2)"},1.5); tl.to("#g1a",{x:10,duration:0.05,yoyo:true,repeat:9},1.9); tl.from(["#g1b","#g1bl"],{scale:0,opacity:0,duration:0.4,ease:"back.out(2.5)"},6.5);'))

# 2) EXPLICACAO — grafico (comparacao), regua do A: numero 24px acima da barra
base = 690; hr = 250; hg = 84; ns = 110
chart = sub("c1t", 230, "JUROS AO ANO") + f'''
  <div id="c1ax" style="position:absolute;left:230px;top:{base}px;width:620px;height:5px;background:#cfe0f2"></div>
  <div class="a-bar" id="c1r" style="left:270px;top:{base-hr}px;bottom:auto;height:{hr}px;width:220px;background:#e5484d"></div>
  <div class="a-big" id="c1rn" style="left:230px;top:{base-hr-24-ns}px;width:300px;font-size:{ns}px">12%</div>
  <div class="a-bar" id="c1g" style="left:590px;top:{base-hg}px;bottom:auto;height:{hg}px;width:220px;background:#33d17a"></div>
  <div class="a-big" id="c1gn" style="left:550px;top:{base-hg-24-ns}px;width:300px;font-size:{ns}px">~4%</div>
  <div class="a-lbl" id="c1rl" style="left:230px;top:{base+20}px;width:300px;font-size:36px;color:#fff">BANCO</div>
  <div class="a-lbl" id="c1gl" style="left:550px;top:{base+20}px;width:300px;font-size:36px;color:#fff">PROGRAMA CAIXA</div>'''
add(grp("c1", 7.6, 23.4, chart + pill("c1p", 250, 780, "pra quem ganha até 6 salários", 38),
    'tl.from("#c1t",{y:-40,opacity:0,duration:0.3},9.6); tl.from("#c1ax",{scaleX:0,duration:0.4},9.7); tl.from("#c1r",{scaleY:0,transformOrigin:"50% 100%",duration:0.7,ease:"back.out(1.4)"},12.5); tl.from(["#c1rn","#c1rl"],{y:60,opacity:0,duration:0.4},12.9); tl.from("#c1g",{scaleY:0,transformOrigin:"50% 100%",duration:0.7,ease:"back.out(1.4)"},18.9); tl.from(["#c1gn","#c1gl"],{y:60,opacity:0,duration:0.4},19.3); pop("#c1p",20.9);'))

# 3) CONCLUSAO — carimbo (~70% da largura, sozinho na tela)
stamp = '''<div id="s1" style="position:absolute;left:170px;top:330px;width:740px;height:290px;transform:rotate(-5deg)"><div style="position:absolute;inset:0;border:12px solid #ffc23a;border-radius:30px;background:#0d1724"></div>
  <div class="a-big a-am" style="left:0;top:38px;width:740px;font-size:140px">1/3 DO JURO</div><div class="a-lbl" style="left:0;top:200px;width:740px;font-size:38px;color:#fff">do que você pagaria no banco</div></div>'''
add(grp("s1g", 23.4, 28.8, stamp, 'tl.fromTo("#s1",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.in"},23.45);'))

# 4) IMPACTO NA PARCELA — tipografia + seta
parc = sub("p1t", 230, "ISSO MUDA TUDO NA") + '''
  <div class="a-big" id="p1a" style="top:300px;font-size:190px">PARCELA</div>
  <svg id="p1s" width="160" height="200" viewBox="0 0 160 200" style="position:absolute;left:460px;top:520px"><path d="M80 10 V160 M20 110 L80 175 L140 110" fill="none" stroke="#33d17a" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
add(grp("p1", 28.8, 34.5, parc, 'tl.from("#p1t",{y:-40,opacity:0,duration:0.3},28.85); tl.from("#p1a",{scale:2.2,opacity:0,duration:0.35,ease:"back.out(2)"},30.4); tl.from("#p1s",{y:-80,opacity:0,duration:0.4,ease:"bounce.out"},31.7); tl.to("#p1s",{y:30,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut"},32.2);'))

# 5) TOUR — etiquetas (lista)
tags = [("cozinha", 36.7, 0), ("varanda pro verde", 37.6, 0), ("quarto com beliche", 40.6, 0), ("academia", 42.6, 0), ("piscina", 43.4, 0), ("pet place", 44.3, 0), ("5 min da USP", 45.3, 1)]
pos = [(150, 320), (530, 320), (150, 410), (630, 410), (150, 500), (430, 500), (350, 600)]
th = "".join(pill(f"t{k}", x, y, t, 42, "#3ec3f0" if blue else None) for k, ((t, _, blue), (x, y)) in enumerate(zip(tags, pos)))
add(grp("t", 34.5, 48.5, sub("tt", 230, "O QUE ESSE JURO MENOR TE DÁ") + th,
    'tl.from("#tt",{y:-40,opacity:0,duration:0.3},35.2);' + "".join(f'pop("#t{k}",{t});' for k, (_, t, _) in enumerate(tags))))

# 6) VENDAS + NATAL — cena inteira em ~70% (titulo, icones e calendario)
xm = '''<div id="nw" style="position:absolute;left:0;top:0;width:1080px;height:800px;transform:scale(0.7);transform-origin:540px 230px">
  <div class="a-big" id="nh" style="top:230px;font-size:110px">VENDAS <span class="a-cy">ABERTAS</span></div>
  <svg id="ntr" width="300" height="372" viewBox="0 0 420 520" style="position:absolute;left:390px;top:380px">
   <g id="ntree"><polygon points="210,20 330,200 90,200" fill="#1f9d55"/><polygon points="210,110 370,330 50,330" fill="#1f9d55"/><polygon points="210,220 400,470 20,470" fill="#1f9d55"/><rect x="185" y="470" width="50" height="45" fill="#7a4a21"/>
   <circle cx="170" cy="260" r="16" fill="#ffc23a"/><circle cx="260" cy="320" r="16" fill="#e5484d"/><circle cx="200" cy="400" r="16" fill="#3ec3f0"/><circle cx="300" cy="420" r="16" fill="#ffc23a"/><circle cx="130" cy="410" r="16" fill="#e5484d"/><polygon points="210,0 222,30 252,30 228,48 236,78 210,60 184,78 192,48 168,30 198,30" fill="#ffc23a"/></g>
   <g id="nbld"><rect x="110" y="60" width="200" height="455" rx="10" fill="#2c5a86"/>''' + "".join(f'<rect x="{130 + c * 62}" y="{90 + r * 58}" width="38" height="36" rx="5" fill="#ffd27a"/>' for r in range(7) for c in range(3)) + '''</g></svg>
  <div id="nc" style="position:absolute;left:310px;top:400px;width:460px;height:300px;border-radius:30px;background:#fff;color:#0d1724;text-align:center;overflow:hidden">
   <div style="height:34px;background:#e5484d"></div>
   <div id="nm1" style="position:absolute;left:0;top:80px;width:460px;font-family:Anton;font-size:140px;line-height:1">DEZ/26</div>
   <div id="nm2" style="position:absolute;left:0;top:80px;width:460px;font-family:Anton;font-size:140px;line-height:1;color:#1f9d55">JAN/27</div></div>
 </div>'''
add(grp("n", 48.5, 56.6, xm + pill("np", 290, 660, "natal com a planta na mão", 40),
    'tl.from("#nh",{y:-40,opacity:0,duration:0.3},48.65); tl.set(["#nbld","#nc","#nm2","#ntr","#np"],{opacity:0},0); tl.to("#ntr",{opacity:1,duration:0.01},51.6); tl.from("#ntr",{scale:0,duration:0.5,ease:"back.out(2)"},51.6); tl.to("#np",{opacity:1,duration:0.01},51.9); tl.from("#np",{scale:0,duration:0.4,ease:"back.out(2.4)"},51.9); tl.to("#ntree",{opacity:0,duration:0.4},53.4); tl.to("#nbld",{opacity:1,duration:0.4},53.4); tl.from("#nbld",{scaleY:0,transformOrigin:"50% 100%",duration:0.5},53.4); tl.to(["#ntr","#np"],{opacity:0,duration:0.2},54.5); tl.to("#nc",{opacity:1,duration:0.2},54.6); tl.to("#nm1",{rotationX:90,opacity:0,duration:0.3},55.3); tl.to("#nm2",{opacity:1,duration:0.01},55.6); tl.from("#nm2",{rotationX:-90,duration:0.3},55.6);'))

# 7) CTA (rosto em tela cheia)
ch, cj = cta("k", 56.75, "e garanta sua simulação antes do fim do ano", "")
add(grp("k", 56.6, D + 0.2, '<div style="position:absolute;left:0;top:90px;width:1080px;height:1000px">' + ch + '</div>', cj))

h = page("ju", D, "".join(H), "".join(JS), [], [], 0)
h = h.replace('"__AMP__"', '""')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ju.html")
open(out, "w", encoding="utf-8").write(h)
# SFX
J2 = "".join(JS); snd = []
for a in re.findall(r'show\("#\w+", ([\d.]+),', J2):
    if float(a) > 0.5: snd.append(dict(file="assets/sfx/fast-whoosh.wav", at=float(a), db=-22))
for a in re.findall(r'pop\("#\w+", ?([\d.]+)', J2): snd.append(dict(file="assets/sfx/pop.wav", at=float(a) + 0.2, db=-24))
snd += [dict(file="assets/sfx/dull-thud.wav", at=23.75, db=-18), dict(file="assets/sfx/tick.wav", at=12.6, db=-24), dict(file="assets/sfx/tick.wav", at=19.0, db=-24), dict(file="assets/sfx/notification-ding.wav", at=57.3, db=-18), dict(file="assets/sfx/coin.wav", at=31.8, db=-22)]
json.dump([s for s in snd if s["at"] < D - 0.3], open(out.replace(".html", ".sfx.json"), "w"))
print("ok", D, len(h))
