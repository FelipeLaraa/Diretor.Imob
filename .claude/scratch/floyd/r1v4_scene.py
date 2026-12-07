import json, os, re
H = os.path.expanduser("~")
J = H + "/Downloads/editonny/2026-11-12-floyd-jaguare/r1"
D = 23.85; VID = "r1"
words = json.load(open(J + "/edit/transcripts/fala.json", encoding="utf-8"))["words"]

CSS = """
@font-face{font-family:OswaldF;src:url("assets/fonts/Oswald.ttf") format("truetype");font-weight:100 900;font-display:block}
@font-face{font-family:BarlowF;src:url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype");font-weight:700;font-display:block}
#r1-root{position:absolute;inset:0;overflow:hidden;color:#fff;pointer-events:none}
#r1-root div,#r1-root span,#r1-root svg{box-sizing:border-box}
.os{font-family:OswaldF;font-weight:700;line-height:1;text-transform:uppercase}
.bc{font-family:BarlowF;font-weight:700;text-transform:uppercase;letter-spacing:.22em;line-height:1}
.g{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}
.ctr{position:absolute;left:0;width:1080px;text-align:center}
.sh{text-shadow:0 4px 18px rgba(0,0,0,.7)}
.dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,20,34,.55),rgba(8,20,34,.28) 14%,rgba(8,20,34,0) 26%,rgba(8,20,34,0) 70%,rgba(8,20,34,.3) 78%,rgba(8,20,34,.6) 100%)}
.rm{position:absolute;right:40px;top:1186px}
.rt{background:#0D2238;color:#fff;font-family:BarlowF;font-weight:700;text-transform:uppercase;font-size:62px;letter-spacing:.14em;line-height:1;padding:14px 30px 14px 36px;border-radius:14px;box-shadow:0 10px 26px rgba(0,0,0,.45);white-space:nowrap;display:flex;align-items:center;gap:18px}
.ru{height:10px;border-radius:5px;background:#F2B33D;margin-top:10px;transform-origin:100% 50%;box-shadow:0 4px 10px rgba(0,0,0,.35)}
.cp{display:inline-flex;align-items:center;gap:14px;background:#0D2238;color:#fff;font-family:BarlowF;font-weight:700;text-transform:uppercase;font-size:56px;letter-spacing:.14em;line-height:1;padding:14px 30px;border-radius:999px;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.pill{position:absolute;display:flex;align-items:center;justify-content:center;gap:16px;background:#0D2238;color:#fff;border-radius:999px;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.pill i{display:block;width:56px;height:56px;border-radius:50%;background:#F2B33D}
.tagn{position:absolute;left:0;width:1080px;display:flex;justify-content:center}
.tagn span{display:inline-block;border-radius:16px;padding:16px 44px;white-space:nowrap;box-shadow:0 10px 26px rgba(0,0,0,.38)}
.lg{font-family:OswaldF;font-weight:700;text-transform:uppercase;font-size:96px;line-height:128px;height:128px;white-space:nowrap;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.8),0 2px 5px rgba(0,0,0,.55);text-align:center}
.lg em{font-style:normal;color:#F2B33D}
.L{position:absolute;left:0;top:1356px;width:1080px;height:128px;opacity:0}
.lbl{position:absolute;text-align:left;color:#fff;font-size:42px;letter-spacing:.06em;line-height:1.05;text-shadow:0 3px 10px rgba(0,0,0,.7);width:260px}
</style>"""

H_, J_ = "", ""
def add(h, j=""):
    global H_, J_
    H_ += h + "\n"; J_ += j + "\n"
def grp(i, a, z, inner, js):
    add(f'<div class="g" id="{i}">{inner}</div>', f'show("#{i}",{a},{z});' + js)

add('<div class="dim"></div>')

# ---------- pino Jaguare (fio): grande no gancho -> canto sup esq no meio ----------
add('<div class="pill os" id="pino" style="left:375px;top:150px;width:330px;height:96px;font-size:46px;transform-origin:0 0;opacity:0"><i style="width:54px;height:54px"></i>Jaguaré</div>',
    'tl.fromTo("#pino",{y:-60,opacity:0},{y:0,opacity:1,duration:0.45,ease:"back.out(2)"},0.25);'
    'tl.to("#pino",{x:-335,y:50,scale:0.65,duration:0.5,ease:"power3.inOut"},4.3);'
    'tl.to("#pino",{scale:0.85,duration:0.2,yoyo:true,repeat:1,ease:"sine.inOut"},20.5);')

# ---------- F1 gancho: PROPOSTA COM + contador ----------
grp("g1", 2.5, 4.5,
    '<div class="bc ctr sh" id="k0" style="top:262px;font-size:42px">proposta com</div>'
    '<div class="ctr" style="top:312px"><div id="k1" style="display:inline-block"><div id="stp" class="os" style="transform:rotate(-4deg);border-radius:14px;background:#F2B33D;padding:8px 56px 14px;text-align:center;box-shadow:0 14px 36px rgba(0,0,0,.45);display:inline-block">'
    '<div id="cnt" style="font-size:126px;color:#0D2238;width:520px;text-align:center;line-height:1">R$ 800</div>'
    '<div id="kd" class="bc" style="font-size:36px;color:#0D2238;margin-top:2px;letter-spacing:.3em">de entrada</div></div></div></div>',
    'tl.fromTo("#k0",{y:-20,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},2.6);'
    'const cv={v:0};'
    'tl.fromTo("#k1",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"back.out(2)"},2.82);'
    'tl.to(cv,{v:800,duration:0.2,ease:"power2.out",onUpdate:()=>{$("cnt").textContent="R$ "+Math.round(cv.v)}},2.82);'
    'tl.fromTo("#k1",{scale:1},{scale:1.12,duration:0.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false},3.05);'
    'tl.fromTo("#kd",{opacity:0,y:10},{opacity:1,y:0,duration:0.3,ease:"power3.out"},3.84);')

# ---------- F2 ATE 100% (compacto) ----------
grp("g2", 6.25, 7.8,
    '<div class="tagn" style="top:290px"><div id="b0" style="display:flex;align-items:baseline;gap:22px;background:#0D2238;border-radius:26px;padding:10px 44px 16px;box-shadow:0 12px 30px rgba(0,0,0,.45)">'
    '<span class="bc" style="font-size:44px">até</span><span class="os" id="b2" style="font-size:120px;color:#F2B33D;width:300px;text-align:center">100%</span>'
    '<span class="bc" id="b3" style="font-size:46px;letter-spacing:.18em">financiado</span></div></div>',
    'const pv={v:0}; tl.fromTo("#b0",{scale:0.7,opacity:0,y:-20},{scale:1,opacity:1,y:0,duration:0.35,ease:"back.out(2)"},6.3);'
    'tl.to(pv,{v:100,duration:0.2,ease:"power2.out",onUpdate:()=>{$("b2").textContent=Math.round(pv.v)+"%"}},6.48);'
    'tl.fromTo("#b3",{opacity:0,x:-20},{opacity:1,x:0,duration:0.3,ease:"power3.out"},6.9);')

# ---------- F3 renda -> simulacao (2 chips compactos) ----------
grp("g3a", 9.0, 10.5,
    '<div class="tagn" style="top:200px"><span id="r1a" class="os" style="background:#0D2238;font-size:64px">sua renda</span></div>',
    'pop("#r1a",9.06);')
grp("g3b", 10.1, 11.7,
    '<div class="tagn" style="top:320px"><span id="r1b" class="os" style="background:#F2B33D;color:#0D2238;font-size:64px">simulação na Caixa</span></div>',
    'pop("#r1b",10.18);')

# ---------- rotulos de comodo (meio direita) ----------
ARR='<svg width="52" height="40" viewBox="0 0 52 40"><path d="M4 20 H44 M28 5 L46 20 L28 35" stroke="#F2B33D" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'
def room(i, a, z, html, t0):
    grp(i, a, z, f'<div class="rm" id="{i}c"><div class="rt">{html}</div><div class="ru" id="{i}u"></div></div>',
        f'tl.fromTo("#{i}c",{{x:70,opacity:0}},{{x:0,opacity:1,duration:0.35,ease:"power3.out"}},{t0});'
        f'tl.fromTo("#{i}u",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power2.out"}},{t0+0.2});')
room("rm0", 4.3, 5.35, "entra comigo " + ARR, 4.35)
room("rm1", 5.3, 6.8, "sala", 5.35)
room("rm2", 6.8, 8.7, "cozinha <b style='color:#F2B33D'>+</b> lavanderia", 6.85)
room("rm3", 8.7, 10.3, "quarto", 8.75)
room("rm4", 10.3, 12.2, "banheiro", 10.35)
room("rm5", 16.0, 17.9, "2º quarto", 16.05)
room("rm6", 17.9, 19.95, "cozinha", 17.95)

# ---------- F4 mapa ----------
def pinsvg(i, x, y):
    return (f'<svg id="{i}" width="56" height="74" viewBox="0 0 56 74" style="position:absolute;left:{x-28}px;top:{y-74}px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.5));opacity:0">'
            f'<path d="M28 74 C8 46 0 36 0 28 A28 28 0 1 1 56 28 C56 36 48 46 28 74Z" fill="#F2B33D"/><circle cx="28" cy="28" r="11" fill="#0D2238"/></svg>')
def line(i, x1, y1, x2, y2):
    return f'<line id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-opacity=".75" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round" opacity="0"/>'
panel = (
 '<div id="mp" style="position:absolute;left:60px;top:285px;width:960px;height:460px;border-radius:40px;background:#0D2238;box-shadow:0 18px 44px rgba(0,0,0,.5);overflow:hidden">'
 '<svg width="960" height="460" style="position:absolute;left:0;top:0">'
 '<g stroke="#2F6FA8" stroke-opacity=".28" stroke-width="3"><line x1="0" y1="90" x2="960" y2="90"/><line x1="0" y1="230" x2="960" y2="230"/><line x1="0" y1="370" x2="960" y2="370"/><line x1="90" y1="0" x2="90" y2="460"/><line x1="250" y1="0" x2="250" y2="460"/><line x1="700" y1="0" x2="700" y2="460"/><line x1="850" y1="0" x2="850" y2="460"/></g>'
 '<ellipse cx="790" cy="130" rx="150" ry="85" fill="#1E5B3A" fill-opacity=".9"/>'
 '<polygon points="340,0 440,0 610,460 510,460" fill="#2F6FA8" fill-opacity=".85"/>'
 '<line x1="390" y1="0" x2="560" y2="460" stroke="#0D2238" stroke-opacity=".55" stroke-width="4" stroke-dasharray="22 18"/>'
 '<line x1="454" y1="0" x2="624" y2="460" stroke="#fff" stroke-opacity=".7" stroke-width="4" stroke-dasharray="5 9"/>'
 + line("l1", 300, 380, 790, 160) + line("l2", 300, 380, 600, 350) + line("l3", 300, 380, 482, 262) +
 '</svg>'
 '<div class="pill os" id="mj" style="left:40px;top:342px;width:260px;height:76px;font-size:42px;gap:12px;background:#2F6FA8"><i style="width:40px;height:40px"></i>Jaguaré</div>'
 + pinsvg("pn1", 790, 160) + pinsvg("pn2", 600, 350) + pinsvg("pn3", 482, 262) +
 '<div class="lbl bc" id="lb1" style="left:500px;top:98px;width:245px;text-align:right;opacity:0">Parque<br>Villa-Lobos</div>'
 '<div class="lbl bc" id="lb2" style="left:638px;top:285px;opacity:0">Estação<br>Villa-Lobos</div>'
 '<div class="lbl bc" id="lb3" style="left:200px;top:180px;width:240px;opacity:0;text-align:right;color:#fff">Marginal<br>Pinheiros</div>'
 '<svg id="an" width="70" height="110" viewBox="0 0 70 110" style="position:absolute;left:378px;top:8px;opacity:0;transform:rotate(-20deg);filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))"><path d="M35 106 V24" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M8 44 L35 8 L62 44" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'
 '<svg id="as" width="70" height="110" viewBox="0 0 70 110" style="position:absolute;left:501px;top:340px;opacity:0;transform:rotate(-20deg);filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))"><path d="M35 4 V86" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M8 66 L35 102 L62 66" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'
 '<div class="os" id="tn" style="position:absolute;left:225px;top:40px;width:140px;text-align:right;font-size:46px;color:#F2B33D;opacity:0">norte</div>'
 '<div class="os" id="ts" style="position:absolute;left:580px;top:388px;font-size:46px;color:#F2B33D;opacity:0">sul</div>'
 '</div>')
LN = {"l1": (300, 380, 790, 160), "l2": (300, 380, 600, 350), "l3": (300, 380, 482, 262)}
def drop(i, lab, t, ln):
    x1, y1, x2, y2 = LN[ln]
    return (f'tl.fromTo("#{i}",{{y:-260,opacity:0}},{{y:0,opacity:1,duration:0.5,ease:"bounce.out"}},{t-0.2:.2f});'
            f'tl.fromTo("#{lab}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{t+0.2:.2f});'
            f'tl.set("#{ln}",{{opacity:1}},{t-0.2:.2f});'
            f'tl.fromTo("#{ln}",{{attr:{{x2:{x1},y2:{y1}}}}},{{attr:{{x2:{x2},y2:{y2}}},duration:0.4,ease:"power2.out",immediateRender:false}},{t-0.2:.2f});')
grp("g4", 12.4, 20.1, panel,
    'tl.fromTo("#mp",{y:-60,opacity:0,scale:0.92},{y:0,opacity:1,scale:1,duration:0.45,ease:"power3.out"},12.45);'
    'tl.fromTo("#mj",{scale:0},{scale:1,duration:0.35,ease:"back.out(2.4)"},12.55);'
    + drop("pn1", "lb1", 12.96, "l1") + drop("pn3", "lb3", 13.96, "l3") + drop("pn2", "lb2", 14.90, "l2") +
    'tl.fromTo("#an",{y:20,opacity:0},{y:0,opacity:1,duration:0.35,ease:"power3.out"},18.05); tl.fromTo("#tn",{opacity:0,x:-14},{opacity:1,x:0,duration:0.3},18.12);'
    'tl.fromTo("#as",{y:-20,opacity:0},{y:0,opacity:1,duration:0.35,ease:"power3.out"},19.46); tl.fromTo("#ts",{opacity:0,x:-14},{opacity:1,x:0,duration:0.3},19.52);')

# ---------- F5 CTA ----------
grp("g5", 19.98, D + 0.5,
    '<div class="os ctr sh" id="c1" style="top:190px;font-size:100px">Me chama</div>'
    '<div class="os" id="c2" style="position:absolute;left:170px;top:300px;width:740px;height:150px;background:#F2B33D;color:#0D2238;font-size:112px;border-radius:24px;display:flex;align-items:center;justify-content:center;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(0,0,0,.4)">no direct</div>'
    '<div class="bc ctr sh" id="c3" style="top:478px;font-size:44px;letter-spacing:.14em">que eu te passo o seu cenário</div>',
    'tl.fromTo("#c1",{y:-50,opacity:0},{y:0,opacity:1,duration:0.4,ease:"back.out(2)"},20.1);'
    'tl.fromTo("#c2",{clipPath:"inset(0 100% 0 0)"},{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"},20.5);'
    'tl.to("#c2",{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"},20.95);'
    'tl.fromTo("#c3",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"power3.out"},21.1);')

# ---------- legenda ----------
def norm(w): return re.sub(r"[,.;:!?]", "", w.lower())
HLS = {"r$ 800", "entrada", "100%", "financiamento", "renda", "simulação", "caixa", "parque", "marginal", "estação", "acesso", "norte", "sul", "cenário", "chame", "apartamentos"}
toks = []
for w in words:
    t = norm(w["text"])
    if t == "800" and toks and toks[-1]["t"] == "r$":
        toks[-1]["t"] = "r$ 800"; toks[-1]["e"] = w["end"]; continue
    if t == "no" and toks and toks[-1]["t"] in ("tanto", "quanto"): continue
    toks.append(dict(t=t, s=w["start"], e=w["end"], end=w["text"].rstrip()[-1] in ".?!,"))
PH = "são apartamentos|que eu consigo|formalizar uma|proposta com|r$ 800|de entrada|e o mais|bacana é que|você consegue|até 100%|de financiamento|dependendo da|sua renda|e da sua|simulação de|financiamento|com a caixa|próximo aqui ao|parque|villa-lobos|marginal pinheiros|estação|villa-lobos|tendo|fácil acesso|tanto sentido|norte|quanto sentido|sul|me chame aqui|que eu vou|te passar|o seu cenário".split("|")
for i in range(len(toks)-2):
    if toks[i]["t"] == "aqui" and toks[i+1]["t"] == "é" and toks[i+2]["t"] == "o":
        toks[i+1] = dict(t="ao", s=toks[i+1]["s"], e=toks[i+2]["e"], end=False); del toks[i+2]; break
chunks = []; k = 0
for ph in PH:
    n = len(ph.replace("r$ 800", "r$800").split())
    c = toks[k:k + n]; k += n
    assert " ".join(x["t"] for x in c) == ph, (ph, c)
    chunks.append(c)
assert k == len(toks), (k, len(toks))
shows = []; prev_end = 0
for c in chunks:
    sh = max(c[0]["s"] - 0.2, prev_end, 0); shows.append(sh); prev_end = c[-1]["e"]
lh = ""; lj = ""
for i, c in enumerate(chunks):
    sh = shows[i]; le = c[-1]["e"]
    nxt = shows[i + 1] if i + 1 < len(chunks) else D
    en = min(max(le + 0.3, sh + 0.9), nxt, D)
    hit = False; parts = []
    for x in c:
        if not hit and x["t"] in HLS:
            parts.append(f"<em>{x['t']}</em>"); hit = True
        else: parts.append(x["t"])
    lh += f'<div class="L" id="L{i}"><div class="lg">{" ".join(parts)}</div></div>'
    lj += f'tl.fromTo("#L{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.14,ease:"power2.out"}},{sh:.2f}); tl.set("#L{i}",{{opacity:0}},{en:.2f});'
add(lh, lj)
json.dump([dict(show=round(shows[i], 2), text=" ".join(x["t"] for x in c), n=len(" ".join(x["t"] for x in c))) for i, c in enumerate(chunks)], open(J + "/legenda-chunks.json", "w"), ensure_ascii=False, indent=1)

JS0 = """  const $ = (i) => document.getElementById(i);
  const tl = gsap.timeline({ paused: true });
  const show = (g, a, z) => { tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: (g=="#g5"?0.05:0.2) }, a); tl.to(g, { opacity: 0, duration: 0.2 }, z - 0.2); };
  const pop = (el, t) => tl.fromTo(el, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.4)" }, t);
"""
page = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="UTF-8"/><title>{VID}</title></head>
<body>
<template id="{VID}-template">
<style>{CSS}
<div id="{VID}-root" data-composition-id="{VID}" data-width="1080" data-height="1920" data-duration="{D}">
{H_}</div>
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
snd = [(W, 0.25, -24), (P, 2.6, -24), (TK, 2.82, -26), (C_, 3.05, -20), (W, 4.3, -20), (W, 6.3, -24), (P, 6.9, -26),
       (TK, 9.06, -24), (TK, 10.18, -24), (W, 12.45, -22), (P, 13.11, -22), (P, 14.11, -22), (P, 15.05, -22),
       (TK, 5.4, -28), (TK, 6.9, -30), (TK, 8.8, -28), (TK, 10.4, -28), (TK, 16.1, -28), (TK, 18.0, -28),
       (W, 18.12, -24), (P, 19.52, -24), (W, 20.1, -22), (DG, 20.52, -20)]
json.dump([dict(file=f"assets/sfx/{f}.wav", at=round(a, 2), db=d) for f, a, d in snd], open(J + "/sfx.json", "w"))
print("ok", len(chunks), "chunks")
