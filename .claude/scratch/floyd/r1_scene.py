import json, os, re
H = os.path.expanduser("~")
J = H + "/Downloads/editonny/2026-11-12-floyd-jaguare/r1"
D = 25.47; VID = "r1"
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
.dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,20,34,.7),rgba(8,20,34,.5) 24%,rgba(8,20,34,0) 42%,rgba(8,20,34,0) 56%,rgba(8,20,34,.6) 76%,rgba(8,20,34,.82) 100%)}
.pill{position:absolute;display:flex;align-items:center;justify-content:center;gap:16px;background:#0D2238;color:#fff;border-radius:999px;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.pill i{display:block;width:56px;height:56px;border-radius:50%;background:#F2B33D}
.tagn{position:absolute;left:0;width:1080px;display:flex;justify-content:center}
.tagn span{display:inline-block;border-radius:16px;padding:16px 44px;white-space:nowrap;box-shadow:0 10px 26px rgba(0,0,0,.38)}
.lg{font-family:OswaldF;font-weight:700;text-transform:uppercase;font-size:96px;line-height:128px;height:128px;white-space:nowrap;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.8),0 2px 5px rgba(0,0,0,.55);text-align:center}
.lg em{font-style:normal;color:#F2B33D}
.L{position:absolute;left:0;top:1356px;width:1080px;height:128px;opacity:0}
.lbl{position:absolute;text-align:left;color:#fff;font-size:38px;letter-spacing:.08em;line-height:1.05;text-shadow:0 3px 10px rgba(0,0,0,.7);width:240px}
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
    'tl.to("#pino",{x:-335,y:-90,scale:0.65,duration:0.5,ease:"power3.inOut"},4.3);'
    'tl.to("#pino",{scale:0.85,duration:0.2,yoyo:true,repeat:1,ease:"sine.inOut"},22.15);')

# ---------- F1 gancho: PROPOSTA COM + contador ----------
grp("g1", 2.2, 4.5,
    '<div class="bc ctr sh" id="k0" style="top:262px;font-size:42px">proposta com</div>'
    '<div class="ctr" style="top:312px"><div id="k1" style="display:inline-block"><div id="stp" class="os" style="transform:rotate(-4deg);border-radius:14px;background:#F2B33D;padding:8px 56px 14px;text-align:center;box-shadow:0 14px 36px rgba(0,0,0,.45);display:inline-block">'
    '<div id="cnt" style="font-size:126px;color:#0D2238;width:520px;text-align:center;line-height:1">R$ 800</div>'
    '<div id="kd" class="bc" style="font-size:36px;color:#0D2238;margin-top:2px;letter-spacing:.3em">de entrada</div></div></div></div>',
    'tl.fromTo("#k0",{y:-20,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},2.28);'
    'const cv={v:0};'
    'tl.fromTo("#k1",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"back.out(2)"},2.5);'
    'tl.to(cv,{v:800,duration:0.6,ease:"power2.out",onUpdate:()=>{$("cnt").textContent="R$ "+Math.round(cv.v)}},2.5);'
    'tl.fromTo("#k1",{scale:1},{scale:1.12,duration:0.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false},3.1);'
    'tl.fromTo("#kd",{opacity:0,y:10},{opacity:1,y:0,duration:0.3,ease:"power3.out"},3.5);')

# ---------- F2 ATE 100% ----------
grp("g2", 6.5, 8.7,
    '<div style="position:absolute;left:150px;top:210px;width:96px;height:380px;border-radius:48px;background:rgba(255,255,255,.28);box-shadow:0 8px 22px rgba(0,0,0,.35)"></div>'
    '<div id="bf" style="position:absolute;left:150px;top:210px;width:96px;height:380px;border-radius:48px;background:#F2B33D;transform-origin:50% 100%"></div>'
    '<div class="bc sh" id="b1" style="position:absolute;left:300px;top:226px;font-size:60px">até</div>'
    '<div class="os sh" id="b2" style="position:absolute;left:300px;top:286px;font-size:230px;color:#F2B33D;width:560px;text-align:left">100%</div>'
    '<div class="bc sh" id="b3" style="position:absolute;left:304px;top:540px;font-size:62px;letter-spacing:.22em">financiado</div>',
    'const pv={v:0}; tl.fromTo("#bf",{scaleY:0},{scaleY:1,duration:0.75,ease:"power2.out"},6.62);'
    'tl.to(pv,{v:100,duration:0.75,ease:"power2.out",onUpdate:()=>{$("b2").textContent=Math.round(pv.v)+"%"}},6.62);'
    'tl.fromTo("#b1",{x:-30,opacity:0},{x:0,opacity:1,duration:0.35,ease:"power3.out"},6.52);'
    'tl.fromTo("#b3",{x:-30,opacity:0},{x:0,opacity:1,duration:0.35,ease:"power3.out"},7.4);')

# ---------- F3 renda -> simulacao ----------
ARW = '<svg id="rw" width="90" height="110" viewBox="0 0 90 110" style="position:absolute;left:495px;top:365px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))"><path d="M45 4 V78" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" fill="none" stroke-dasharray="76" stroke-dashoffset="76" id="rwl"/><path d="M14 62 L45 100 L76 62" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none" id="rwh" opacity="0"/></svg>'
grp("g3", 9.15, 12.45,
    '<div class="tagn" style="top:250px"><span id="r1a" class="os" style="background:#0D2238;font-size:76px">sua renda</span></div>' + ARW +
    '<div class="tagn" style="top:490px"><span id="r1b" class="os" style="background:#F2B33D;color:#0D2238;font-size:76px">simulação na Caixa</span></div>',
    'pop("#r1a",9.22); tl.to("#rwl",{attr:{"stroke-dashoffset":0},duration:0.3,ease:"power2.out"},9.8); tl.set("#rwh",{opacity:1},10.05);'
    'pop("#r1b",10.32);')

# ---------- F4 mapa ----------
def pinsvg(i, x, y):
    return (f'<svg id="{i}" width="56" height="74" viewBox="0 0 56 74" style="position:absolute;left:{x-28}px;top:{y-74}px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.5));opacity:0">'
            f'<path d="M28 74 C8 46 0 36 0 28 A28 28 0 1 1 56 28 C56 36 48 46 28 74Z" fill="#F2B33D"/><circle cx="28" cy="28" r="11" fill="#0D2238"/></svg>')
def line(i, x1, y1, x2, y2):
    return f'<line id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-opacity=".75" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round" opacity="0"/>'
panel = (
 '<div id="mp" style="position:absolute;left:60px;top:180px;width:960px;height:460px;border-radius:40px;background:#0D2238;box-shadow:0 18px 44px rgba(0,0,0,.5);overflow:hidden">'
 '<svg width="960" height="460" style="position:absolute;left:0;top:0">'
 '<g stroke="#2F6FA8" stroke-opacity=".28" stroke-width="3"><line x1="0" y1="90" x2="960" y2="90"/><line x1="0" y1="230" x2="740" y2="230"/><line x1="0" y1="370" x2="960" y2="370"/><line x1="90" y1="0" x2="90" y2="460"/><line x1="300" y1="0" x2="300" y2="460"/><line x1="560" y1="0" x2="560" y2="460"/></g>'
 '<ellipse cx="130" cy="110" rx="150" ry="85" fill="#1E5B3A" fill-opacity=".85"/>'
 '<rect x="740" y="0" width="76" height="460" fill="#2F6FA8" fill-opacity=".75"/>'
 '<line x1="778" y1="0" x2="778" y2="460" stroke="#0D2238" stroke-opacity=".55" stroke-width="4" stroke-dasharray="22 18"/>'
 + line("l1", 330, 262, 130, 150) + line("l2", 330, 262, 470, 150) + line("l3", 445, 290, 778, 232) +
 '</svg>'
 '<div class="pill os" id="mj" style="left:215px;top:255px;width:230px;height:70px;font-size:34px;gap:12px;background:#2F6FA8"><i style="width:36px;height:36px"></i>Jaguaré</div>'
 + pinsvg("pn1", 130, 150) + pinsvg("pn2", 470, 150) + pinsvg("pn3", 778, 232) +
 '<div class="lbl bc" id="lb1" style="left:170px;top:88px;opacity:0">Parque<br>Villa-Lobos</div>'
 '<div class="lbl bc" id="lb2" style="left:510px;top:88px;opacity:0">Estação<br>Villa-Lobos</div>'
 '<div class="lbl bc" id="lb3" style="left:470px;top:345px;opacity:0;text-align:right;color:#fff">Marginal<br>Pinheiros</div>'
 '<svg id="an" width="70" height="110" viewBox="0 0 70 110" style="position:absolute;left:743px;top:40px;opacity:0;filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))"><path d="M35 106 V24" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M8 44 L35 8 L62 44" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'
 '<svg id="as" width="70" height="110" viewBox="0 0 70 110" style="position:absolute;left:743px;top:270px;opacity:0;filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))"><path d="M35 4 V86" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M8 66 L35 102 L62 66" stroke="#F2B33D" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'
 '<div class="os" id="tn" style="position:absolute;left:826px;top:70px;font-size:50px;color:#F2B33D;opacity:0">norte</div>'
 '<div class="os" id="ts" style="position:absolute;left:830px;top:310px;font-size:50px;color:#F2B33D;opacity:0">sul</div>'
 '</div>')
LN = {"l1": (330, 262, 130, 150), "l2": (330, 262, 470, 150), "l3": (445, 290, 778, 232)}
def drop(i, lab, t, ln):
    x1, y1, x2, y2 = LN[ln]
    return (f'tl.fromTo("#{i}",{{y:-260,opacity:0}},{{y:0,opacity:1,duration:0.5,ease:"bounce.out"}},{t-0.2:.2f});'
            f'tl.fromTo("#{lab}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{t+0.2:.2f});'
            f'tl.set("#{ln}",{{opacity:1}},{t-0.2:.2f});'
            f'tl.fromTo("#{ln}",{{attr:{{x2:{x1},y2:{y1}}}}},{{attr:{{x2:{x2},y2:{y2}}},duration:0.4,ease:"power2.out",immediateRender:false}},{t-0.2:.2f});')
grp("g4", 12.85, 21.62, panel,
    'tl.fromTo("#mp",{y:-60,opacity:0,scale:0.92},{y:0,opacity:1,scale:1,duration:0.45,ease:"power3.out"},12.9);'
    'tl.fromTo("#mj",{scale:0},{scale:1,duration:0.35,ease:"back.out(2.4)"},13.0);'
    + drop("pn1", "lb1", 13.22, "l1") + drop("pn3", "lb3", 14.20, "l3") + drop("pn2", "lb2", 15.22, "l2") +
    'tl.fromTo("#an",{y:20,opacity:0},{y:0,opacity:1,duration:0.35,ease:"power3.out"},19.65); tl.fromTo("#tn",{opacity:0,x:-14},{opacity:1,x:0,duration:0.3},19.8);'
    'tl.fromTo("#as",{y:-20,opacity:0},{y:0,opacity:1,duration:0.35,ease:"power3.out"},20.55); tl.fromTo("#ts",{opacity:0,x:-14},{opacity:1,x:0,duration:0.3},20.9);')

# ---------- F5 CTA ----------
grp("g5", 21.55, D + 0.5,
    '<div class="os ctr sh" id="c1" style="top:190px;font-size:100px">Me chama</div>'
    '<div class="os" id="c2" style="position:absolute;left:170px;top:300px;width:740px;height:150px;background:#F2B33D;color:#0D2238;font-size:112px;border-radius:24px;display:flex;align-items:center;justify-content:center;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(0,0,0,.4)">no direct</div>'
    '<div class="bc ctr sh" id="c3" style="top:478px;font-size:44px;letter-spacing:.14em">que eu te passo o seu cenário</div>',
    'tl.fromTo("#c1",{y:-50,opacity:0},{y:0,opacity:1,duration:0.4,ease:"back.out(2)"},21.74);'
    'tl.fromTo("#c2",{clipPath:"inset(0 100% 0 0)"},{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"},22.15);'
    'tl.to("#c2",{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"},22.6);'
    'tl.fromTo("#c3",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"power3.out"},22.9);')

# ---------- legenda ----------
def norm(w): return re.sub(r"[,.;:!?]", "", w.lower())
HLS = {"r$ 800", "entrada", "100%", "financiamento", "renda", "simulação", "caixa", "parque", "marginal", "estação", "acesso", "norte", "sul", "cenário", "chame", "apartamentos"}
toks = []
for w in words:
    t = norm(w["text"])
    if t == "800" and toks and toks[-1]["t"] == "r$":
        toks[-1]["t"] = "r$ 800"; toks[-1]["e"] = w["end"]; continue
    toks.append(dict(t=t, s=w["start"], e=w["end"], end=w["text"].rstrip()[-1] in ".?!,"))
PH = "são apartamentos|que eu consigo|te formalizar|uma proposta|com r$ 800|de entrada|e o mais|bacana é que|você consegue|até 100%|de financiamento|dependendo da|sua renda|e da sua|simulação de|financiamento|com a caixa|próximo aqui ao|parque|villa-lobos|marginal|pinheiros|estação|villa-lobos|tendo|fácil acesso|tanto sentido|norte|quanto sentido|sul|me chame aqui|que eu vou|te passar|o seu cenário".split("|")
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
snd = [(W, 0.25, -24), (P, 2.3, -24), (TK, 2.5, -26), (C_, 3.1, -20), (W, 4.3, -22), (W, 6.5, -22), (P, 7.4, -26),
       (TK, 9.22, -24), (TK, 10.32, -24), (W, 12.9, -22), (P, 13.45, -22), (P, 14.4, -22), (P, 15.42, -22), (TK, 17.4, -28),
       (W, 19.65, -22), (W, 20.85, -22), (W, 21.74, -22), (DG, 22.2, -20)]
json.dump([dict(file=f"assets/sfx/{f}.wav", at=round(a, 2), db=d) for f, a, d in snd], open(J + "/sfx.json", "w"))
print("ok", len(chunks), "chunks")
