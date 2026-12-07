import json, os, re
H0 = os.path.expanduser("~")
J = H0 + "/Downloads/editonny/2026-11-12-floyd-jaguare/r2"
D = 19.5; VID = "fr2"

CSS = """
@font-face{font-family:OswF;src:url("assets/fonts/Oswald.ttf") format("truetype");font-weight:200 700;font-display:block}
@font-face{font-family:BarF;src:url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype");font-weight:700;font-display:block}
#fr2-root{position:absolute;inset:0;overflow:hidden;color:#fff;pointer-events:none}
#fr2-root div,#fr2-root span,#fr2-root svg{box-sizing:border-box}
.os{font-family:OswF;font-weight:700;text-transform:uppercase;line-height:1}
.bc{font-family:BarF;font-weight:700;text-transform:uppercase;line-height:1}
.a-g{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}
.ctr{position:absolute;left:0;width:1080px;text-align:center}
.pin{position:absolute;left:0;top:0;display:flex;align-items:center;gap:10px;background:#0D2238;color:#fff;border-radius:999px;padding:10px 24px 10px 12px;box-shadow:0 8px 22px rgba(0,0,0,.4);font-family:OswF;font-weight:700;font-size:30px;text-transform:uppercase;line-height:1;transform-origin:0 0;white-space:nowrap;opacity:0}
.pin i{width:30px;height:30px;border-radius:50%;background:#F2B33D;display:block}
.stamp{background:#F2B33D;color:#0D2238;border-radius:20px;text-align:center;box-shadow:0 14px 34px rgba(0,0,0,.4);display:inline-block;transform:rotate(-4deg)}
.lab{position:absolute;left:40px;display:inline-block}
.lab .t{background:#0D2238;color:#fff;font-family:BarF;font-weight:700;text-transform:uppercase;font-size:88px;letter-spacing:.14em;line-height:1;padding:18px 40px 18px 46px;border-radius:16px;box-shadow:0 10px 26px rgba(0,0,0,.45);white-space:nowrap}
.lab .t b{color:#F2B33D;font-weight:700;display:inline-block}
.lab .u{height:12px;border-radius:6px;background:#F2B33D;margin-top:12px;transform-origin:0 50%;box-shadow:0 4px 10px rgba(0,0,0,.35)}
.dimG{position:absolute;inset:0;opacity:0;background:linear-gradient(180deg,rgba(8,20,34,.6),rgba(8,20,34,0) 40%,rgba(8,20,34,0) 70%,rgba(8,20,34,.45))}
.dimF{position:absolute;inset:0;opacity:0;background:rgba(8,20,34,.55)}
</style>"""

H = ""; J_ = ""
def add(h, j=""):
    global H, J_
    H += h + "\n"; J_ += j + "\n"
def grp(i, a, z, inner, js):
    add(f'<div class="a-g" id="{i}">{inner}</div>', f'show("#{i}",{a},{z});' + js)

add('<div class="dimG" id="dg"></div><div class="dimF" id="df"></div>',
    'tl.set("#dg",{opacity:1},0); tl.set("#df",{opacity:1},16.73);')

ARR = '<svg id="arr" width="130" height="80" viewBox="0 0 150 90" style="margin-left:18px;position:relative;top:6px"><path d="M6 45 H112 M84 12 L128 45 L84 78" fill="none" stroke="#F2B33D" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# ---- gancho 0.2-3.0
grp("g1", 0.2, 3.0,
    '<div class="ctr" style="top:290px"><div class="stamp" id="st1" style="padding:14px 64px 20px"><div class="os" id="cnt" style="font-size:168px">R$ 0</div><div class="bc" style="font-size:46px;letter-spacing:.28em;margin-top:6px">de entrada</div></div></div>'
    '<div class="ctr os" id="ent" style="top:590px;font-size:86px;display:flex;justify-content:center;align-items:center;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">entra comigo' + ARR + '</div>',
    'tl.fromTo("#st1",{scale:0.4,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2)"},0.45);'
    'const o={v:0}; tl.to(o,{v:800,duration:0.7,ease:"power2.out",onUpdate:()=>{document.getElementById("cnt").textContent="R$ "+Math.round(o.v);}},0.55);'
    'tl.fromTo("#st1",{scale:1},{scale:1.08,duration:0.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false},1.25);'
    'tl.fromTo("#ent",{x:-140,opacity:0},{x:0,opacity:1,duration:0.4,ease:"power3.out"},1.45);'
    'tl.fromTo("#arr",{x:0},{x:26,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false},1.95);')

# ---- rotulos de comodo
def lab(i, a, z, html, t0):
    return (i, a, z, f'<div class="lab" id="{i}" style="top:230px"><div class="t">{html}</div><div class="u" id="{i}u"></div></div>', t0)
for (i, a, z, h, t0) in [lab("b1", 3.1, 5.5, "banheiro", 3.2), lab("b2", 5.6, 8.5, "cozinha <b id='plus'>+</b> lavanderia", 5.7), lab("b3", 8.6, 13.3, "sala", 8.7)]:
    j = (f'tl.fromTo("#{i}",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:0.4,ease:"power3.out"}},{t0});'
         f'tl.fromTo("#{i}u",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power2.out"}},{t0+0.35});')
    if i == "b2": j += 'tl.fromTo("#plus",{scale:1},{scale:1.5,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false},6.4);'
    grp("g_" + i, a, z, h, j)

# ---- stand
grp("g5", 13.8, 16.5,
    '<div class="ctr" style="top:300px"><div class="stamp" id="lz" style="padding:20px 58px"><div class="os" style="font-size:112px">lazer</div><div class="os" style="font-size:112px">completo</div></div></div>',
    'tl.fromTo("#lz",{scale:2.6,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.in"},13.9);')
add('<div id="flash" style="position:absolute;inset:0;background:#fff;opacity:0"></div>',
    'tl.set("#flash",{opacity:0.92},13.4); tl.set("#flash",{opacity:0.5},13.43); tl.set("#flash",{opacity:0},13.47);')

# ---- final
grp("g6", 16.73, D + 0.4,
    '<div class="os ctr" id="f1" style="top:350px;font-size:170px;color:#F2B33D;text-shadow:0 8px 28px rgba(0,0,0,.55)">R$ 800</div>'
    '<div class="bc ctr" id="f2" style="top:540px;font-size:52px;letter-spacing:.3em;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.6)">de entrada</div>'
    '<div class="os ctr" id="f3" style="top:660px;font-size:104px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">me chama</div>'
    '<div class="os" id="f4" style="position:absolute;left:150px;top:790px;width:780px;height:170px;background:#F2B33D;color:#0D2238;font-size:124px;border-radius:24px;display:flex;align-items:center;justify-content:center;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(0,0,0,.4)">no direct</div>',
    'tl.fromTo("#f1",{y:50,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},16.95);'
    'tl.fromTo("#f2",{opacity:0},{opacity:1,duration:0.3},17.2);'
    'tl.fromTo("#f3",{y:-50,opacity:0},{y:0,opacity:1,duration:0.4,ease:"back.out(2)"},17.45);'
    'tl.fromTo("#f4",{clipPath:"inset(0 100% 0 0)",opacity:1},{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"},17.7);'
    'tl.to("#f4",{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"},18.15);')

# ---- pino: gancho grande -> canto -> final grande
add('<div class="pin" id="pin"><i></i>Jaguaré</div>',
    'gsap.set("#pin",{x:379,y:184,scale:1.6});'
    'tl.fromTo("#pin",{opacity:0,y:120},{opacity:1,y:184,duration:0.4,ease:"back.out(2)"},0.3);'
    'tl.to("#pin",{x:40,y:60,scale:1,duration:0.5,ease:"power3.inOut"},2.9);'
    'tl.to("#pin",{x:379,y:190,scale:1.6,duration:0.5,ease:"power3.inOut"},16.73);')

JS0 = """  const $ = (i) => document.getElementById(i);
  const tl = gsap.timeline({ paused: true });
  const show = (g, a, z) => { tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: 0.2 }, a); tl.to(g, { opacity: 0, duration: 0.2 }, z - 0.2); };
"""
page = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="UTF-8"/><title>{VID}</title></head>
<body>
<template id="{VID}-template">
<style>{CSS}
<div id="fr2-root" data-composition-id="{VID}" data-width="1080" data-height="1920" data-duration="{D}">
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

W, P, TK, C_, DG = "fast-whoosh", "pop", "tick", "coin", "notification-ding"
snd = [(W, .4, -16), (C_, 1.25, -14), (P, 3.2, -16), (P, 5.7, -16), (P, 8.7, -16), (W, 13.4, -16), (TK, 13.9, -18), (P, 16.85, -16), (DG, 17.7, -12)]
json.dump([dict(file=f"assets/sfx/{f}.wav", at=round(a, 2), db=d) for f, a, d in snd], open(J + "/sfx.json", "w"))
print("ok")
