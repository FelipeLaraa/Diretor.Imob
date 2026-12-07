import json, os, sys, re
H0 = os.path.expanduser("~")
J = H0 + "/Downloads/editonny/2026-11-12-floyd-jaguare/r3"
D = 25.1; VID = "fr3"
words = json.load(open(J + "/edit/words.json", encoding="utf-8"))
# correcoes (Whisper pos "1."/"2."/"3." fora do lugar; tempos reais por silencedetect)
words[16].update(w="Um", s=6.41, e=6.61); words[24].update(w="Dois", s=9.99, e=10.40); words[32].update(w="Três", s=14.06, e=14.40)
words[15]["e"] = 5.53; words[31]["e"] = 13.2

CSS = """
@font-face{font-family:OswF;src:url("assets/fonts/Oswald.ttf") format("truetype");font-weight:200 700;font-display:block}
@font-face{font-family:BarF;src:url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype");font-weight:700;font-display:block}
#fr3-root{position:absolute;inset:0;overflow:hidden;color:#fff;pointer-events:none}
#fr3-root div,#fr3-root span,#fr3-root svg{box-sizing:border-box}
.os{font-family:OswF;font-weight:700;text-transform:uppercase;line-height:1}
.bc{font-family:BarF;font-weight:700;text-transform:uppercase;line-height:1}
.a-g{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}
.ctr{position:absolute;left:0;width:1080px;text-align:center}
.pin{position:absolute;left:0;top:0;display:flex;align-items:center;gap:10px;background:#0D2238;color:#fff;border-radius:999px;padding:10px 24px 10px 12px;box-shadow:0 8px 22px rgba(0,0,0,.4);font-family:OswF;font-weight:700;font-size:30px;text-transform:uppercase;line-height:1;transform-origin:0 0;white-space:nowrap;opacity:0}
.pin i{width:30px;height:30px;border-radius:50%;background:#F2B33D;display:block}
.step{position:absolute;background:linear-gradient(180deg,#3B7FC0,#255A8E);box-shadow:0 16px 30px rgba(0,0,0,.5);transform-origin:50% 100%}
.step::before{content:"";position:absolute;left:0;right:0;top:0;height:18px;border-radius:14px 14px 0 0;background:#86BBEA}
.etq{position:absolute;left:0;width:1080px;display:flex;justify-content:center}
.etq div{background:#0D2238;color:#fff;font-family:BarF;font-weight:700;text-transform:uppercase;font-size:46px;letter-spacing:.16em;line-height:1;padding:14px 34px 14px 42px;border-radius:14px;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.etq div.o{background:#F2B33D;color:#0D2238;font-family:OswF;letter-spacing:.04em;padding:12px 36px;font-size:56px}
.num{position:absolute;left:20px;top:290px;width:290px;text-align:center;font-family:OswF;font-weight:700;font-size:330px;line-height:330px;height:330px;color:#F2B33D;text-shadow:0 8px 28px rgba(0,0,0,.6)}
.story{position:absolute;left:10px;top:904px;width:210px;height:373px;border-radius:31px;overflow:hidden;background:#000;box-shadow:4px 16px 28px rgba(0,0,0,.5);opacity:0}
.story div{position:absolute;inset:0;background:url(assets/rosto2.jpg) center 40%/cover}
.L{position:absolute;left:0;top:1356px;width:1080px;height:128px;opacity:0}
.lg{font-family:OswF;font-weight:700;text-transform:uppercase;font-size:96px;line-height:128px;height:128px;white-space:nowrap;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.7);text-align:center}
.lg em{font-style:normal;color:#F2B33D}
.dimG{position:absolute;inset:0;opacity:0;background:linear-gradient(180deg,rgba(8,20,34,.6),rgba(8,20,34,0) 38%,rgba(8,20,34,0) 60%,rgba(8,20,34,.62))}
.dimF{position:absolute;inset:0;opacity:0;background:rgba(8,20,34,.38)}
</style>"""

H = ""; J_ = ""
def add(h, j=""):
    global H, J_
    H += h + "\n"; J_ += j + "\n"
def grp(i, a, z, inner, js):
    add(f'<div class="a-g" id="{i}">{inner}</div>', f'show("#{i}",{a},{z});' + js)

# fundos escurecidos
add('<div class="dimG" id="dg"></div><div class="dimF" id="df"></div>',
    'tl.set("#dg",{opacity:1},0); tl.set("#df",{opacity:1},0); tl.set("#df",{opacity:0},3.6); tl.set("#df",{opacity:0.15},20.55);')

# ---- G1 gancho (0-3.5)
ARROW = '<svg width="150" height="90" viewBox="0 0 150 90" style="margin:0 14px;position:relative;top:4px"><path d="M6 45 H112 M84 12 L128 45 L84 78" fill="none" stroke="#F2B33D" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg>'
grp("g1", 0, 3.6,
    '<div class="ctr os" id="t1" style="top:340px;font-size:138px;display:flex;justify-content:center;align-items:center;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.55)">aluguel' + ARROW + 'chave</div>'
    '<div class="ctr" style="top:520px"><span id="imp" style="position:relative;display:inline-block;font-family:OswF;font-weight:700;font-size:112px;line-height:1;color:#fff;text-transform:uppercase;text-shadow:0 6px 24px rgba(0,0,0,.55)">impossível'
    '<i id="sk" style="position:absolute;left:-30px;right:-30px;top:48%;height:20px;border-radius:10px;background:#F2B33D;transform-origin:0 50%;box-shadow:0 4px 12px rgba(0,0,0,.4)"></i>'
    '<svg id="skh" width="54" height="64" viewBox="0 0 54 64" style="position:absolute;right:-76px;top:26px;overflow:visible"><path d="M0 4 L50 32 L0 60Z" fill="#F2B33D"/></svg></span></div>',
    'tl.fromTo("#t1",{y:70,opacity:0},{y:0,opacity:1,duration:0.45,ease:"power3.out"},0.45);'
    'tl.fromTo("#imp",{y:40,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},1.9);'
    'tl.fromTo("#sk",{scaleX:0},{scaleX:1,duration:0.28,ease:"power2.out"},2.4);'
    'tl.fromTo("#skh",{x:-860,opacity:0},{x:0,opacity:1,duration:0.28,ease:"power2.out"},2.4);'
    'tl.to("#imp",{opacity:0.55,duration:0.2},2.75);')

# ---- G2 escada (3.6-17.3)
def blk(i, x, y, w, h, extra=""):
    return f'<div class="step" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px 14px 0 0;{extra}"></div>'
g2 = ('<div class="step" id="fl" style="left:40px;top:620px;width:260px;height:20px;border-radius:10px;transform-origin:0 50%"></div>'
      + blk("s1", 300, 560, 200, 80) + blk("s2", 500, 500, 200, 140) + blk("s3", 700, 440, 350, 200)
      + '<div class="os ctr" id="cnt" style="left:500px;width:200px;top:548px;font-size:56px;color:#F2B33D;text-align:center;opacity:0">R$ 0</div>'
      + '<div id="dfr" style="position:absolute;left:918px;top:214px;width:132px;height:226px;border-radius:66px 66px 0 0;background:#0D2238;opacity:0"></div><div id="dbg" style="position:absolute;left:930px;top:226px;width:108px;height:214px;border-radius:54px 54px 0 0;background:linear-gradient(180deg,#FFFFFF,#FFE9A8);opacity:0;box-shadow:0 0 50px rgba(255,230,150,.9)"></div>'
      + '<div id="door" style="position:absolute;left:930px;top:226px;width:108px;height:214px;border-radius:54px 54px 0 0;background:#F2B33D;transform-origin:0 50%;opacity:0;box-shadow:0 10px 26px rgba(0,0,0,.4)"><i style="position:absolute;right:16px;top:118px;width:18px;height:18px;border-radius:50%;background:#0D2238;display:block"></i></div>'
      + '<div class="num" id="n1" style="opacity:0">1</div><div class="num" id="n2" style="opacity:0">2</div><div class="num" id="n3" style="opacity:0">3</div>'
      + '<div class="etq" id="e1" style="top:196px;opacity:0"><div>simulação na Caixa</div></div>'
      + '<div class="etq" id="e3" style="top:190px;opacity:0"><div class="o">ATÉ 100%</div></div>')
j2 = ('tl.from("#fl",{scaleX:0,duration:0.3,ease:"power2.out"},3.7);'
      'tl.from("#s1",{scaleY:0,duration:0.3,ease:"back.out(1.8)"},3.85); tl.from("#s2",{scaleY:0,duration:0.3,ease:"back.out(1.8)"},4.05); tl.from("#s3",{scaleY:0,duration:0.3,ease:"back.out(1.8)"},4.25);'
      'const num=(id,t)=>tl.fromTo(id,{y:90,opacity:0,scale:0.7},{y:0,opacity:1,scale:1,duration:0.4,ease:"back.out(2)"},t);'
      'num("#n1",6.41); tl.to("#n1",{opacity:0,y:-30,duration:0.15},9.8);'
      'num("#n2",9.99); tl.to("#n2",{opacity:0,y:-30,duration:0.15},13.9);'
      'num("#n3",14.06); tl.to("#n3",{opacity:0,duration:0.2},17.0);'
      'tl.fromTo("#e1",{y:-30,opacity:0},{y:0,opacity:1,duration:0.35,ease:"back.out(2)"},6.89); tl.to("#e1",{opacity:0,duration:0.2},9.6);'
      'tl.fromTo("#e3",{y:-30,opacity:0},{y:0,opacity:1,duration:0.35,ease:"back.out(2)"},15.5);'
      'tl.set("#cnt",{opacity:1},11.6); const o={v:0}; tl.to(o,{v:800,duration:0.66,ease:"power2.out",onUpdate:()=>{document.getElementById("cnt").textContent="R$ "+Math.round(o.v);}},11.66);'
      'tl.fromTo("#cnt",{scale:1},{scale:1.18,duration:0.12,yoyo:true,repeat:1,ease:"power2.out"},12.3);'
      'tl.fromTo("#dfr",{opacity:0,y:60},{opacity:1,y:0,duration:0.35,ease:"back.out(2)"},14.4); tl.fromTo("#door",{opacity:0,y:60},{opacity:1,y:0,duration:0.35,ease:"back.out(2)",immediateRender:false},14.4);'
      'tl.set("#dbg",{opacity:1},16.47); tl.to("#door",{scaleX:0.1,duration:0.28,ease:"power2.in"},16.47);')
grp("g2", 3.6, 17.3, g2, j2)

# ---- G3 mapa (17.2-20.6)
DROP = '<svg id="{i}" width="80" height="102" viewBox="0 0 120 150" style="position:absolute;left:{x}px;top:{y}px;filter:drop-shadow(0 8px 12px rgba(0,0,0,.5))"><path d="M60 150 C14 90 0 66 0 56 A60 60 0 1 1 120 56 C120 66 106 90 60 150Z" fill="#F2B33D"/><circle cx="60" cy="56" r="22" fill="#0D2238"/></svg>'
g3 = ('<div id="pan" style="position:absolute;left:60px;top:190px;width:960px;height:430px;border-radius:36px;background:rgba(47,111,168,.96);box-shadow:0 18px 44px rgba(0,0,0,.45)"></div>'
      '<div class="bc" id="pt" style="position:absolute;left:100px;top:226px;font-size:34px;letter-spacing:.3em;color:#F2B33D">perto de</div>'
      '<svg width="1080" height="700" style="position:absolute;left:0;top:0;overflow:visible"><line id="la" x1="350" y1="412" x2="640" y2="372" stroke="#F2B33D" stroke-width="7" stroke-linecap="round" stroke-dasharray="14 16"/>'
      '<line id="lb" x1="350" y1="420" x2="900" y2="505" stroke="#F2B33D" stroke-width="7" stroke-linecap="round" stroke-dasharray="14 16"/></svg>'
      + DROP.format(i="da", x=600, y=270) + DROP.format(i="db", x=860, y=403)
      + '<div class="bc" id="ta" style="position:absolute;top:222px;left:370px;width:560px;text-align:center;white-space:nowrap;font-size:54px;letter-spacing:.06em;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.45)">Parque Villa-Lobos</div>'
      '<div class="bc" id="tb" style="position:absolute;left:740px;top:520px;width:290px;text-align:center;font-size:54px;letter-spacing:.06em;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.45)">Estação</div>'
      '<div id="ga" style="position:absolute;left:628px;top:362px;width:24px;height:24px;border-radius:50%;background:#F2B33D;opacity:.55"></div><div id="gb" style="position:absolute;left:888px;top:494px;width:24px;height:24px;border-radius:50%;background:#F2B33D;opacity:.55"></div>')
j3 = ('tl.fromTo("#pan",{scale:0.9,opacity:0,transformOrigin:"50% 0%"},{scale:1,opacity:1,duration:0.3,ease:"back.out(1.4)"},17.25);'
      'tl.set(["#la","#lb"],{opacity:0.35},0);'
      'tl.fromTo("#la",{opacity:0.35},{opacity:1,duration:0.2,immediateRender:false},18.3); tl.fromTo("#lb",{opacity:0.35},{opacity:1,duration:0.2,immediateRender:false},19.3);'
      'tl.fromTo("#da",{y:-330,opacity:0},{y:0,opacity:1,duration:0.7,ease:"bounce.out"},18.3); tl.to("#ga",{opacity:0,duration:0.1},18.9);'
      'tl.fromTo("#db",{y:-330,opacity:0},{y:0,opacity:1,duration:0.7,ease:"bounce.out"},19.15); tl.to("#gb",{opacity:0,duration:0.1},19.75);')
grp("g3", 17.2, 20.6, g3, j3)
# ---- pino (fio): gancho grande -> pe da escada -> degraus -> mapa -> canto
add('<div class="pin" id="pin"><i></i>Jaguaré</div>',
    'gsap.set("#pin",{x:349,y:196,scale:1.9});'
    'tl.fromTo("#pin",{opacity:0,y:150},{opacity:1,y:196,duration:0.4,ease:"back.out(2)"},0.3);'
    'tl.to("#pin",{x:70,y:570,scale:1,duration:0.5,ease:"power3.inOut"},3.75);'
    'tl.to("#pin",{x:310,y:510,duration:0.4,ease:"back.out(1.6)"},6.45);'
    'tl.to("#pin",{x:510,y:450,duration:0.4,ease:"back.out(1.6)"},10.05);'
    'tl.to("#pin",{x:715,y:390,duration:0.4,ease:"back.out(1.6)"},14.1);'
    'tl.to("#pin",{x:930,y:390,duration:0.3,ease:"power2.in"},16.2); tl.to("#pin",{opacity:0,duration:0.2},16.5);'
    'tl.set("#pin",{x:100,y:395,scale:1.15},17.2); tl.fromTo("#pin",{opacity:0},{opacity:1,duration:0.12,immediateRender:false},17.25);'
    'tl.to("#pin",{x:40,y:60,scale:1,duration:0.45,ease:"power3.inOut"},20.5);')


# ---- Story
add('<div class="story" id="story"><div id="st"></div></div>',
    'gsap.set("#story",{rotation:-4}); tl.fromTo("#story",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.45,ease:"back.out(1.8)"},3.7);'
    'tl.fromTo("#st",{scale:1},{scale:1.05,duration:16.8,ease:"none"},3.7);'
    'tl.to("#story",{scale:0.8,opacity:0,duration:0.2,ease:"power2.in"},20.4);')

# ---- G4 CTA
grp("g4", 20.55, D + 0.4,
    '<div class="os ctr" id="k1" style="top:196px;font-size:104px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">me chama</div>'
    '<div class="os" id="k2" style="position:absolute;left:150px;top:330px;width:780px;height:170px;background:#F2B33D;color:#0D2238;font-size:124px;border-radius:24px;display:flex;align-items:center;justify-content:center;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(0,0,0,.4)">no direct</div>'
    '<div class="bc ctr" id="k3" style="top:540px;font-size:48px;letter-spacing:.08em;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.65)">que eu te passo o seu cenário</div>',
    'tl.fromTo("#k1",{y:-60,opacity:0},{y:0,opacity:1,duration:0.4,ease:"back.out(2)"},20.7);'
    'tl.fromTo("#k2",{clipPath:"inset(0 100% 0 0)",opacity:1},{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"},21.15);'
    'tl.to("#k2",{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"},21.6);'
    'tl.fromTo("#k3",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"power3.out"},22.0);')

# flash branco (transicao especial: porta abre)
add('<div id="flash" style="position:absolute;inset:0;background:#fff;opacity:0"></div>',
    'tl.set("#flash",{opacity:0.92},16.47); tl.set("#flash",{opacity:0.5},16.5); tl.set("#flash",{opacity:0},16.54);')

# ---- legenda
CH = [(0,1,"paga <em>aluguel</em>"),(2,3,"no <em>jaguaré</em>"),(4,6,"e acha que"),(7,8,"comprar é"),(9,9,"<em>impossível?</em>"),
 (10,12,"olha o <em>caminho</em>"),(13,15,"em <em>três</em> passos"),(16,18,"um: a <em>simulação</em>"),(19,20,"na <em>Caixa</em>"),(21,23,"pela sua <em>renda</em>"),
 (24,26,"dois: a <em>proposta</em>"),(27,29,"com <em>R$ 800</em>"),(30,31,"de entrada"),(32,33,"três: <em>financiamento</em>"),(34,38,"de até <em>100%</em>"),
 (39,40,"tudo isso"),(41,43,"perto do parque"),(44,44,"<em>Villa-Lobos</em>"),(45,47,"e da <em>estação</em>"),(48,49,"me <em>chama</em>"),(50,51,"no <em>direct</em>"),
 (52,55,"que eu te passo"),(56,58,"o seu <em>cenário</em>")]
shows = []; prev = 0.0
for a, b, t in CH:
    sh = max(words[a]["s"] - 0.2, prev, 0.0); shows.append(sh); prev = words[b]["e"]
lh = ""; lj = ""
for i, (a, b, t) in enumerate(CH):
    sh = shows[i]; le = words[b]["e"]; nxt = shows[i+1] if i + 1 < len(CH) else D
    en = min(max(le + 0.3, sh + 0.8), nxt, D)
    n = len(re.sub(r"<[^>]+>", "", t)); fs = 96 if n <= 15 else int(96 * 15 / n)
    lh += f'<div class="L" id="L{i}"><div class="lg" style="font-size:{fs}px">{t}</div></div>'
    lj += f'tl.fromTo("#L{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.14,ease:"power2.out"}},{sh:.2f}); tl.set("#L{i}",{{opacity:0}},{en:.2f});'
add(lh, lj)
json.dump([dict(show=round(shows[i], 2), text=re.sub(r"<[^>]+>", "", c[2])) for i, c in enumerate(CH)], open(J + "/legenda-chunks.json", "w"), ensure_ascii=False, indent=1)

JS0 = """  const $ = (i) => document.getElementById(i);
  const tl = gsap.timeline({ paused: true });
  const show = (g, a, z) => { tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: 0.2 }, a); tl.to(g, { opacity: 0, duration: 0.2 }, z - 0.2); };
"""
page = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="UTF-8"/><title>{VID}</title></head>
<body>
<template id="{VID}-template">
<style>{CSS}
<div id="fr3-root" data-composition-id="{VID}" data-width="1080" data-height="1920" data-duration="{D}">
{H}</div>
<script>
(function () {{
{JS0}
{J_}
  window.__timelines["{VID}"] = tl;
}})();
</script>
</template>
</body></html>
"""
os.makedirs(J + "/project/compositions/scenes", exist_ok=True)
open(J + f"/project/compositions/scenes/{VID}.html", "w", encoding="utf-8").write(page)

W, P, T, TK, C_, DG = "fast-whoosh", "pop", "dull-thud", "tick", "coin", "notification-ding"
snd = [(P, .35, -24), (TK, 2.4, -24), (W, 3.8, -22), (P, 6.41, -24), (TK, 6.95, -26), (P, 9.99, -24), (C_, 12.3, -22), (P, 14.06, -24), (P, 15.5, -24),
       (DG, 16.47, -20), (W, 17.25, -24), (P, 18.55, -24), (P, 19.45, -24), (DG, 21.5, -20)]
json.dump([dict(file=f"assets/sfx/{f}.wav", at=round(a, 2), db=d) for f, a, d in snd], open(J + "/sfx.json", "w"))
print("ok", len(CH), "chunks")
