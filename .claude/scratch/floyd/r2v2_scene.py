import json, os, re
H0 = os.path.expanduser("~")
J = H0 + "/Downloads/editonny/2026-11-12-floyd-jaguare/r2"
D = 15.5; VID = "fr2"
CTA0 = 12.2   # inicio do CTA na timeline; fonte 9398 12.85 -> 12.2 ; probe.json relativo a 12.0 => +11.35
words = json.load(open(J + "/cta/transcripts/probe.json", encoding="utf-8"))["words"]

CSS = """
@font-face{font-family:OswF;src:url("assets/fonts/Oswald.ttf") format("truetype");font-weight:200 700;font-display:block}
@font-face{font-family:BarF;src:url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype");font-weight:700;font-display:block}
#fr2-root{position:absolute;inset:0;overflow:hidden;color:#fff;pointer-events:none}
#fr2-root div,#fr2-root span,#fr2-root svg{box-sizing:border-box}
.os{font-family:OswF;font-weight:700;text-transform:uppercase;line-height:1}
.bc{font-family:BarF;font-weight:700;text-transform:uppercase;line-height:1}
.sh{text-shadow:0 4px 18px rgba(0,0,0,.7)}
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
.lg{font-family:OswF;font-weight:700;text-transform:uppercase;font-size:96px;line-height:128px;height:128px;white-space:nowrap;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.8),0 2px 5px rgba(0,0,0,.55);text-align:center}
.lg em{font-style:normal;color:#F2B33D}
.L{position:absolute;left:0;top:1356px;width:1080px;height:128px;opacity:0}
</style>"""

H = ""; J_ = ""
def add(h, j=""):
    global H, J_
    H += h + "\n"; J_ += j + "\n"
def grp(i, a, z, inner, js, fade_in=0.2):
    add(f'<div class="a-g" id="{i}">{inner}</div>', f'show("#{i}",{a},{z},{fade_in});' + js)

add('<div class="dimG" id="dg"></div>', 'tl.set("#dg",{opacity:1},0);')

ARR = '<svg id="arr" width="130" height="80" viewBox="0 0 150 90" style="margin-left:18px;position:relative;top:6px"><path d="M6 45 H112 M84 12 L128 45 L84 78" fill="none" stroke="#F2B33D" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# ---- gancho 0.2-3.0 : PROPOSTA COM / R$ 800 / DE ENTRADA  + ENTRA COMIGO
grp("g1", 0.1, 3.0,
    '<div class="bc ctr sh" id="k0" style="top:312px;font-size:50px;letter-spacing:.28em">proposta com</div>'
    '<div class="ctr" style="top:372px"><div class="stamp" id="st1" style="padding:12px 64px 18px"><div class="os" id="cnt" style="font-size:156px">R$ 800</div><div class="bc" style="font-size:44px;letter-spacing:.28em;margin-top:6px">de entrada</div></div></div>'
    '<div class="ctr os" id="ent" style="top:700px;font-size:86px;display:flex;justify-content:center;align-items:center;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">entra comigo' + ARR + '</div>',
    'tl.fromTo("#k0",{y:-20,opacity:0},{y:0,opacity:1,duration:0.3,ease:"power3.out"},0.2);'
    'tl.fromTo("#st1",{scale:0.4,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"back.out(2)"},0.2);'
    'tl.fromTo("#st1",{scale:1},{scale:1.08,duration:0.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false},0.5);'
    'tl.fromTo("#ent",{x:-140,opacity:0},{x:0,opacity:1,duration:0.4,ease:"power3.out"},1.45);'
    'tl.fromTo("#arr",{x:0},{x:26,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false},1.95);')

# ---- rotulos de comodo (y 290: abaixo do pino no canto y200)
def lab(i, a, z, html, t0):
    return (i, a, z, f'<div class="lab" id="{i}" style="top:290px"><div class="t">{html}</div><div class="u" id="{i}u"></div></div>', t0)
for (i, a, z, h, t0) in [lab("b1", 3.1, 4.35, "banheiro", 3.2), lab("b2", 4.4, 7.35, "cozinha <b id='plus'>+</b> lavanderia", 4.5), lab("b3", 7.4, 12.2, "sala", 7.5)]:
    j = (f'tl.fromTo("#{i}",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:0.4,ease:"power3.out"}},{t0});'
         f'tl.fromTo("#{i}u",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power2.out"}},{t0+0.35});')
    if i == "b2": j += 'tl.fromTo("#plus",{scale:1},{scale:1.5,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false},5.2);'
    grp("g_" + i, a, z, h, j)

# ---- CTA = igual ao Reel 1 (ME CHAMA / NO DIRECT / que eu te passo o seu cenario), rosto + voz dele
grp("g5", CTA0 + 0.03, D + 0.5,
    '<div class="os ctr sh" id="c1" style="top:250px;font-size:100px">Me chama</div>'
    '<div class="os" id="c2" style="position:absolute;left:170px;top:360px;width:740px;height:150px;background:#F2B33D;color:#0D2238;font-size:112px;border-radius:24px;display:flex;align-items:center;justify-content:center;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(0,0,0,.4)">no direct</div>'
    '<div class="bc ctr sh" id="c3" style="top:538px;font-size:44px;letter-spacing:.14em">que eu te passo o seu cenário</div>',
    'tl.fromTo("#c1",{y:-50,opacity:0},{y:0,opacity:1,duration:0.4,ease:"back.out(2)"},12.35);'
    'tl.fromTo("#c2",{clipPath:"inset(0 100% 0 0)"},{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"},12.75);'
    'tl.to("#c2",{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"},13.2);'
    'tl.fromTo("#c3",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"power3.out"},13.35);', fade_in=0.05)

# ---- pino (y>=200): grande no gancho -> canto
add('<div class="pin" id="pin"><i></i>Jaguaré</div>',
    'gsap.set("#pin",{x:379,y:210,scale:1.6});'
    'tl.fromTo("#pin",{opacity:0,y:150},{opacity:1,y:210,duration:0.4,ease:"back.out(2)"},0.3);'
    'tl.to("#pin",{x:40,y:200,scale:1,duration:0.5,ease:"power3.inOut"},2.9);'
    f'tl.to("#pin",{{scale:1.18,duration:0.2,yoyo:true,repeat:1,ease:"sine.inOut"}},{CTA0+0.6});')

# ---- legenda do CTA (igual ao Reel 1)
def norm(w): return re.sub(r"[,.;:!?]", "", w.lower())
OFF = 11.35
toks = [dict(t=norm(w["text"]), s=w["start"] + OFF, e=w["end"] + OFF) for w in words]
PH = "me chame aqui|que eu vou|te passar|o seu cenário".split("|")
HLS = {"chame", "cenário"}
chunks = []; k = 0
for ph in PH:
    n = len(ph.split()); c = toks[k:k + n]; k += n
    assert " ".join(x["t"] for x in c) == ph, (ph, c)
    chunks.append(c)
assert k == len(toks)
shows = []; prev_end = CTA0
for c in chunks:
    shows.append(max(c[0]["s"] - 0.2, prev_end, CTA0)); prev_end = c[-1]["e"]
lh = ""; lj = ""
for i, c in enumerate(chunks):
    sh = shows[i]; le = c[-1]["e"]
    nxt = shows[i + 1] if i + 1 < len(chunks) else D
    en = min(max(le + 0.3, sh + 0.9), nxt, D)
    hit = False; parts = []
    for x in c:
        if not hit and x["t"] in HLS: parts.append(f"<em>{x['t']}</em>"); hit = True
        else: parts.append(x["t"])
    lh += f'<div class="L" id="L{i}"><div class="lg">{" ".join(parts)}</div></div>'
    lj += f'tl.fromTo("#L{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.14,ease:"power2.out"}},{sh:.2f}); tl.set("#L{i}",{{opacity:0}},{en:.2f});'
    print("L", round(sh, 2), round(en, 2), " ".join(x["t"] for x in c))
add(lh, lj)

JS0 = """  const $ = (i) => document.getElementById(i);
  const tl = gsap.timeline({ paused: true });
  const show = (g, a, z, fi) => { tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: (fi||0.2) }, a); tl.to(g, { opacity: 0, duration: 0.2 }, z - 0.2); };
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
snd = [(W, .15, -18), (C_, 0.3, -16), (P, 3.2, -18), (P, 4.5, -18), (P, 7.5, -18), (W, CTA0 + 0.15, -22), (DG, 12.77, -20)]
json.dump([dict(file=f"assets/sfx/{f}.wav", at=round(a, 2), db=d) for f, a, d in snd], open(J + "/sfx.json", "w"))
print("ok")
