import json, os, re, sys
H = os.path.expanduser("~")
J = H + "/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor"
D = 41.4; VID = "pp"
words = json.load(open(J + "/edit/words.json", encoding="utf-8"))

CSS = """
@font-face{font-family:FrauncesPP;src:url("assets/fonts/Fraunces.ttf") format("truetype");font-weight:100 900;font-style:normal;font-display:block}
@font-face{font-family:FrauncesPP;src:url("assets/fonts/Fraunces-Italic.ttf") format("truetype");font-weight:100 900;font-style:italic;font-display:block}
@font-face{font-family:BarlowPP;src:url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype");font-weight:700;font-display:block}
#pp-root{position:absolute;inset:0;overflow:hidden;color:#f3eee2;pointer-events:none}
#pp-root div,#pp-root span,#pp-root i{box-sizing:border-box}
.fr{font-family:FrauncesPP;font-variation-settings:"SOFT" 100,"WONK" 1,"opsz" 144;font-weight:800;line-height:1}
.fri{font-family:FrauncesPP;font-style:italic;font-variation-settings:"SOFT" 100,"opsz" 144;font-weight:500;line-height:1.1}
.bc{font-family:BarlowPP;font-weight:700;text-transform:uppercase;letter-spacing:.32em;line-height:1}
.a-g{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}
.ctr{position:absolute;left:0;width:1080px;text-align:center}
.lg{font-family:FrauncesPP;font-variation-settings:"SOFT" 100,"opsz" 144;font-weight:800;font-size:104px;line-height:128px;height:128px;white-space:nowrap;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.65),0 1px 3px rgba(0,0,0,.5);text-align:center}
.lg em{font-style:italic;font-weight:600;color:#ffb27f}
.lg.d{color:#2c3f22;text-shadow:none}
.lg.d em{color:#e0703a}
.L{position:absolute;left:0;top:1356px;width:1080px;height:128px;opacity:0}
.tag{position:absolute;background:#e0703a;color:#f3eee2;border-radius:999px;white-space:nowrap;box-shadow:0 8px 20px rgba(0,0,0,.28);font-family:FrauncesPP;font-variation-settings:"SOFT" 100,"WONK" 1,"opsz" 144;font-weight:800;line-height:1}
.tagv{background:#446434}
.stamp{transform:rotate(-4deg);border-radius:44px;background:#2c3f22;padding:34px 76px;text-align:center;box-shadow:0 22px 56px rgba(0,0,0,.38);display:inline-block}
.selo{position:absolute;border-radius:50%;background:#446434;display:flex;align-items:center;justify-content:center;text-align:center;color:#f3eee2;line-height:1;box-shadow:0 16px 44px rgba(0,0,0,.38)}
.fig{position:absolute;left:10px;top:904px;width:210px;height:373px;border-radius:31px;background:#2b3326;box-shadow:4px 16px 28px rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center;opacity:0}
.fig span{font-size:210px;color:rgba(243,238,226,.85)}
.it{position:absolute;left:0;width:1080px;text-align:center;color:#f3eee2;text-shadow:0 6px 30px rgba(0,0,0,.6);font-size:140px;line-height:140px;height:140px;white-space:nowrap}
.cine{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.85) 0,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 62%,rgba(0,0,0,.8) 100%),radial-gradient(ellipse at 50% 40%,transparent 40%,rgba(0,0,0,.55) 100%);opacity:0}
.dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,22,12,.6),rgba(15,22,12,.1) 45%,rgba(15,22,12,.65));opacity:0}
.flat{position:absolute;inset:0;opacity:0}
</style>"""

def selo(i, x, y, s, extra=""):
    return f'<div class="selo fr" id="{i}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;font-size:{round(s*0.18)}px;{extra}">Parque<br>das<br>Perdizes</div>'
def stamp(i, top, inner, bg=None):
    st = f"background:{bg};" if bg else ""
    return f'<div class="ctr" style="top:{top}px"><div id="{i}" style="display:inline-block"><div class="stamp" style="{st}">{inner}</div></div></div>'

H, J_ = "", ""
def add(h, j=""):
    global H, J_
    H += h + "\n"; J_ += j + "\n"
def grp(i, a, z, inner, js):
    add(f'<div class="a-g" id="{i}">{inner}</div>', f'show("#{i}",{a},{z});' + js)

# ---------- overlays de fundo ----------
add('<div class="dim" id="dimA"></div><div class="cine" id="cine"></div><div class="cine" id="vig" style="background:radial-gradient(ellipse at 50% 30%,rgba(0,0,0,0) 25%,rgba(0,0,0,.6) 100%)"></div><div class="flat" id="f7" style="background:rgba(15,22,12,.35)"></div><div class="flat" id="f9" style="background:rgba(15,22,12,.55)"></div>',
    'tl.set("#dimA",{opacity:1},0); tl.set("#dimA",{opacity:0},10.71); tl.set("#dimA",{opacity:1},27.66); tl.set("#dimA",{opacity:0},37.78);'
    'tl.set("#vig",{opacity:1},10.71); tl.set("#vig",{opacity:0},16.16); tl.set("#cine",{opacity:1},21.17); tl.set("#cine",{opacity:0},27.66);'
    'tl.set("#f7",{opacity:1},30.61); tl.set("#f7",{opacity:0},35.52); tl.set("#f9",{opacity:1},37.78);')

# ---------- F1 ----------
grp("g1", 0, 6.6,
    '<div class="bc ctr" id="r1" style="top:246px;font-size:56px;letter-spacing:.22em;color:#f3eee2;text-shadow:0 2px 12px rgba(0,0,0,.5)">3 a 6 salários</div>'
    '<div class="fr ctr" id="t1" style="top:336px;font-size:170px;line-height:.95;color:#f3eee2;text-shadow:0 8px 30px rgba(0,0,0,.5)">Barra<br>Funda</div>',
    'tl.fromTo("#r1",{y:-24,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},0.58);'
    'tl.fromTo("#t1",{y:80,opacity:0,filter:"blur(26px)"},{y:0,opacity:1,filter:"blur(0px)",duration:0.45,ease:"power3.out"},4.66);')

# ---------- selo entrada + Figurinha ----------
add(selo("sel1", 260, 580, 560, "opacity:0"),
    'tl.fromTo("#sel1",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.45,ease:"back.out(2)"},6.64); tl.to("#sel1",{scale:0.6,opacity:0,duration:0.35,ease:"power2.in"},7.5);')
add('<div class="fig" id="fig"><span class="fr" id="figq">?</span></div>',
    'gsap.set("#fig",{rotation:-4}); tl.fromTo("#fig",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.45,ease:"back.out(1.8)"},7.14);'
    'tl.call(()=>{$("fig").style.background="#f3eee2"; const q=$("figq"); q.textContent="Perdizes"; q.style.fontSize="44px"; q.style.color="#2c3f22";},null,37.78);'
    'tl.fromTo("#fig",{scale:0.82},{scale:1,duration:0.4,ease:"back.out(3)",immediateRender:false},37.78);')

# ---------- F2 carimbo Cury ----------
grp("g2", 9.3, 10.51,
    stamp("c2", 300, '<div class="fr" style="font-size:150px;color:#ffb27f">Cury</div><div class="bc" style="font-size:56px;letter-spacing:.22em;margin-top:14px;color:#f3eee2">lançamento</div>'),
    'tl.fromTo("#c2",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.in"},9.52);')

# ---------- F3 mapa ----------
grp("g3", 10.6, 16.1,
    '<svg width="1080" height="700" style="position:absolute;left:0;top:0;overflow:visible"><defs><filter id="ds" x="-20%" y="-50%" width="140%" height="200%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity=".4"/></filter><filter id="dl" filterUnits="userSpaceOnUse" x="0" y="380" width="1080" height="130"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity=".4"/></filter></defs>'
    '<line id="m_l" x1="90" y1="440" x2="970" y2="440" stroke="#f3eee2" stroke-width="14" stroke-linecap="round" stroke-dasharray="880" stroke-dashoffset="880" filter="url(#dl)"/>'
    '<circle id="m_s" cx="90" cy="440" r="18" fill="#f3eee2" filter="url(#ds)"/>'
    '<circle id="m_d" cx="970" cy="440" r="20" fill="#e0703a" filter="url(#ds)" style="transform-box:fill-box;transform-origin:center"/></svg>'
    '<div class="fr ctr" id="m_t" style="top:500px;font-size:80px;color:#f3eee2;text-shadow:0 5px 24px rgba(0,0,0,.6)">Palmeiras-Barra Funda</div>'
    + selo("sel2", 40, 170, 160, "opacity:0") +
    '<div id="m_row" style="position:absolute;left:0;top:630px;width:1080px;display:flex;justify-content:center;gap:24px">'
    '<div class="tag" id="e1" style="position:relative;font-size:44px;padding:14px 38px">metrô</div>'
    '<div class="tag tagv" id="e2" style="position:relative;font-size:44px;padding:14px 38px">trem</div>'
    '<div class="tag" id="e3" style="position:relative;font-size:44px;padding:14px 38px">rodoviária</div></div>',
    'tl.to("#m_l",{attr:{"stroke-dashoffset":0},duration:1.2,ease:"power1.inOut"},10.75);'
    'tl.from("#m_s",{scale:0,duration:0.3,ease:"back.out(3)",transformOrigin:"center"},10.75);'
    'tl.from("#m_d",{scale:0,duration:0.4,ease:"back.out(3)"},11.9);'
    'tl.from("#m_t",{opacity:0,y:24,duration:0.4,ease:"power3.out"},11.76);'
    'tl.fromTo("#sel2",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2)"},10.8);'
    'pop("#e1",13.18); pop("#e2",13.86); pop("#e3",14.18);')

# ---------- F4 planta ----------
grp("g4", 16.3, 21.0,
    '<div id="pl" style="position:absolute;left:60px;top:190px;width:960px;height:690px;border-radius:40px;background:#fff url(assets/planta.jpg) center/cover;box-shadow:0 18px 44px rgba(44,63,34,.35)"></div>'
    '<div style="position:absolute;left:260px;top:906px;display:flex;gap:18px">'
    '<div class="tag tagv" id="p1" style="position:relative;font-size:44px;padding:12px 30px">1 e 2 dorms</div>'
    '<div class="tag" id="p2" style="position:relative;font-size:44px;padding:12px 30px">terraço</div>'
    '<div class="tag tagv" id="p3" style="position:relative;font-size:44px;padding:12px 30px">suíte</div></div>',
    'tl.fromTo("#pl",{clipPath:"inset(0% 0% 100% 0% round 40px)"},{clipPath:"inset(0% 0% 0% 0% round 40px)",duration:1.2,ease:"power2.inOut"},16.48);'
    'pop("#p1",17.04); pop("#p2",18.58); pop("#p3",20.08);')

# ---------- F5 lista cinema ----------
items = [("piscina", 22.3), ("beach tennis", 23.06), ("sauna", 24.0), ("academia", 24.6), ("pet place", 25.46), ("churrasqueira", 26.22)]
h5 = '<div class="bc ctr" id="h5" style="top:196px;font-size:56px;letter-spacing:.22em;opacity:.8;color:#f3eee2;text-shadow:0 2px 12px rgba(0,0,0,.5)">no condomínio</div>'
j5 = 'tl.fromTo("#h5",{y:-20,opacity:0},{y:0,opacity:.8,duration:0.4,ease:"power3.out"},21.48);'
for k, (nm, t) in enumerate(items):
    fs = 118 if len(nm) > 11 else 140
    h5 += f'<div class="fr it" id="i{k}" style="top:370px;font-size:{fs}px;opacity:0">{nm}</div>'
    j5 += f'tl.fromTo("#i{k}",{{y:50,opacity:0}},{{y:0,opacity:1,duration:0.25,ease:"power3.out"}},{t});'
    if k >= 1: j5 += f'tl.to("#i{k-1}",{{y:-135,scale:0.457,opacity:0.38,duration:0.25,ease:"power3.out"}},{t-0.12:.2f});'
    if k >= 2: j5 += f'tl.to("#i{k-2}",{{y:-215,opacity:0,duration:0.15}},{t-0.14:.2f});'
grp("g5", 21.37, 27.5, h5, j5)

# ---------- F6 pino ----------
grp("g6", 27.7, 30.4,
    '<div class="bc ctr" id="n1" style="top:226px;font-size:56px;letter-spacing:.22em;color:#f3eee2;text-shadow:0 2px 12px rgba(0,0,0,.5)">na região</div>'
    '<svg id="pin" width="120" height="150" viewBox="0 0 120 150" style="position:absolute;left:480px;top:310px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.45))"><path d="M60 150 C 14 90 0 66 0 56 A60 60 0 1 1 120 56 C120 66 106 90 60 150Z" fill="#446434"/><circle cx="60" cy="56" r="22" fill="#f3eee2"/></svg>'
    '<div class="fr ctr" id="n2" style="top:490px;font-size:90px;line-height:1.05;color:#f3eee2;text-shadow:0 6px 26px rgba(0,0,0,.55)">Parque da<br>Água Branca</div>',
    'tl.set(["#n1","#n2"],{opacity:0},0); tl.fromTo("#n1",{y:-20,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},27.82);'
    'tl.fromTo("#pin",{y:-460,opacity:0},{y:0,opacity:1,duration:0.8,ease:"bounce.out"},28.68);'
    'tl.fromTo("#n2",{y:30,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},28.95);')

# ---------- F7 aluguel -> parcela, carimbo ----------
grp("g7", 31.6, 33.8,
    '<div class="ctr" style="top:330px;height:140px"><span id="alt" class="fr" style="position:relative;display:inline-block;font-size:130px;color:#f3eee2;text-shadow:0 6px 26px rgba(0,0,0,.55)">aluguel<i id="sk" style="position:absolute;left:-14px;right:-14px;top:56%;height:18px;border-radius:9px;background:#e0703a;transform-origin:0 50%"></i></span>'
    '<span id="par" class="fri" style="position:absolute;left:0;right:0;top:0;font-size:140px;line-height:140px;color:#ffb27f;text-shadow:0 6px 26px rgba(0,0,0,.55);opacity:0">parcela</span></div>'
    '<div id="fl" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0"></div>',
    'tl.fromTo("#alt",{y:50,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},31.7);'
    'tl.fromTo("#sk",{scaleX:0},{scaleX:1,duration:0.3,ease:"power2.out"},31.9);'
    'tl.set("#fl",{opacity:0.9},32.24); tl.set("#fl",{opacity:0},32.31);'
    'tl.set("#alt",{opacity:0},32.24); tl.set("#par",{opacity:1},32.24); tl.fromTo("#par",{scale:0.8},{scale:1,duration:0.35,ease:"back.out(3)",immediateRender:false},32.24);')
grp("g7b", 33.9, 35.32,
    stamp("c7", 300, '<div class="fr" style="font-size:150px;color:#f3eee2">troca,</div><div class="fri" style="font-size:100px;margin-top:6px;color:#f3eee2">não soma</div>', "#e0703a"),
    'tl.fromTo("#c7",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.in"},33.97);')

# ---------- F8 ----------
grp("g8", 35.6, 37.58,
    stamp("c8", 260, '<div class="fr" style="font-size:140px;line-height:1.02;color:#f3eee2">Vendas<br>abertas</div>', "#e0703a"),
    'tl.fromTo("#c8",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.in"},35.69);')

# ---------- F9 CTA ----------
grp("g9", 37.7, D + 0.5,
    '<div class="fr ctr" id="k1" style="top:230px;font-size:100px;color:#f3eee2;text-shadow:0 6px 24px rgba(0,0,0,.55)">Comenta</div>'
    '<div class="fr" id="k2" style="position:absolute;left:150px;top:360px;width:780px;height:170px;background:#e0703a;color:#f3eee2;font-size:120px;border-radius:30px;display:flex;align-items:center;justify-content:center;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(0,0,0,.35)">Perdizes</div>'
    '<div class="fri ctr" id="k3" style="left:60px;width:960px;top:560px;font-size:64px;color:#f3eee2;text-shadow:0 4px 16px rgba(0,0,0,.6)">que eu faço a sua simulação</div>',
    'tl.fromTo("#k1",{y:-60,opacity:0},{y:0,opacity:1,duration:0.4,ease:"back.out(2)"},37.78);'
    'tl.fromTo("#k2",{clipPath:"inset(0 100% 0 0)",opacity:1},{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"},38.12);'
    'tl.to("#k2",{scale:1.05,duration:0.35,yoyo:true,repeat:1,ease:"sine.inOut"},38.55);'
    'tl.fromTo("#k3",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"power3.out"},38.66);')
add(selo("sel3", 820, 1660, 200, "opacity:0"),
    'tl.fromTo("#sel3",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.45,ease:"back.out(2)"},37.95);')

# ---------- legenda ----------
def norm(w): return re.sub(r"[,.;:!]", "", w.lower())
HL = [(0, 7.14, {"aluguel?", "barra", "funda", "metrô"}), (7.14, 10.71, {"perdizes", "cury"}), (10.71, 16.36, {"palmeiras-barra", "trem", "rodoviária"}),
      (16.36, 21.37, {"dois", "dormitórios", "terraço", "suíte"}), (21.37, 27.66, {"piscina", "sauna", "churrasqueira"}),
      (27.66, 30.61, {"água", "branca"}), (30.61, 35.52, {"troca", "não", "soma"}), (35.52, 37.78, {"abrir"}), (37.78, 99, {"perdizes"})]
def hl(w, t):
    n = norm(w)
    for a, b, s in HL:
        if a <= t < b and n in s: return True
    return False
GLUE = [("barra", "funda"), ("palmeiras-barra", "funda"), ("parque", "das", "perdizes"), ("água", "branca"), ("pet", "place"), ("beach", "tennis")]
toks = [dict(t=norm(w["w"]), s=w["s"], e=w["e"], h=hl(w["w"], w["s"]), end=w["w"].rstrip()[-1] in ".?!,") for w in words]
units = []; i = 0
while i < len(toks):
    for g in sorted(GLUE, key=len, reverse=True):
        n = len(g)
        if tuple(x["t"] for x in toks[i:i + n]) == g:
            units.append(toks[i:i + n]); i += n; break
    else:
        units.append([toks[i]]); i += 1
chunks = []; cur = []
for u in units:
    ln = sum(len(x["t"]) for x in cur) + len(cur) - 1 if cur else 0
    ul = sum(len(x["t"]) for x in u) + len(u) - 1
    if cur and (len(cur) + len(u) > 3 or ln + 1 + ul > 14):
        chunks.append(cur); cur = []
    cur += u
    if u[-1]["end"]:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
CREME = (16.16, 21.17)
shows = []; prev_end = 0
for c in chunks:
    sh = max(c[0]["s"] - 0.2, prev_end, 0); shows.append(sh); prev_end = c[-1]["e"]
lh = ""; lj = ""; ndark = 0
for i, c in enumerate(chunks):
    sh = shows[i]; le = c[-1]["e"]
    nxt = shows[i + 1] if i + 1 < len(chunks) else D
    en = min(max(le + 0.3, sh + 0.8), nxt, D)
    dark = CREME[0] <= sh < CREME[1]
    ndark += dark
    txt = " ".join(f"<em>{x['t']}</em>" if x["h"] else x["t"] for x in c)
    nch = len(" ".join(x["t"] for x in c)); fsz = 104 if nch <= 16 else int(104 * 16 / nch)
    lh += f'<div class="L" id="L{i}"><div class="lg{" d" if dark else ""}" style="font-size:{fsz}px">{txt}</div></div>'
    lj += f'tl.fromTo("#L{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.14,ease:"power2.out"}},{sh:.2f}); tl.set("#L{i}",{{opacity:0}},{en:.2f});'
add(lh, lj)
json.dump([dict(show=round(shows[i], 2), text=" ".join(x["t"] for x in c)) for i, c in enumerate(chunks)], open(J + "/legenda-chunks.json", "w"), ensure_ascii=False, indent=1)

JS0 = """  const $ = (i) => document.getElementById(i);
  const tl = gsap.timeline({ paused: true });
  const show = (g, a, z) => { tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: 0.2 }, a); tl.to(g, { opacity: 0, duration: 0.2 }, z - 0.2); };
  const pop = (el, t) => tl.fromTo(el, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.4)" }, t);
"""
page = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="UTF-8"/><title>{VID}</title></head>
<body>
<template id="{VID}-template">
<style>{CSS}
<div id="pp-root" data-composition-id="{VID}" data-width="1080" data-height="1920" data-duration="{D}">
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
snd = [(W, .58, -22), (P, 4.66, -24), (W, 6.64, -24), (T, 9.82, -18), (W, 11.46, -22), (P, 13.18, -24), (P, 13.86, -24), (P, 14.18, -24),
       (W, 16.48, -22), (P, 17.04, -24), (P, 18.58, -24), (P, 20.08, -24), (W, 21.48, -22)] + [(TK, t, -26) for _, t in items] + \
      [(P, 28.9, -24), (W, 31.7, -22), (C_, 32.24, -22), (T, 34.27, -18), (T, 35.99, -18), (DG, 37.9, -20)]
json.dump([dict(file=f"assets/sfx/{f}.wav", at=round(a, 2), db=d) for f, a, d in snd], open(J + "/sfx.json", "w"))
print("ok", len(chunks), "chunks", ndark, "dark")
