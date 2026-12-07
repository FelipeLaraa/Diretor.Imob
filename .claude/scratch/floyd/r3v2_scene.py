import json, os, re
H = os.path.expanduser("~")
J = H + "/Downloads/editonny/2026-11-12-floyd-jaguare/r3v2"
D = 18.13; VID = "r3v2"
words = json.load(open(J + "/edit/transcripts/fala.json", encoding="utf-8"))["words"]

CSS = """
@font-face{font-family:OswaldF;src:url("assets/fonts/Oswald.ttf") format("truetype");font-weight:100 900;font-display:block}
@font-face{font-family:BarlowF;src:url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype");font-weight:700;font-display:block}
#r3v2-root{position:absolute;inset:0;overflow:hidden;color:#fff;pointer-events:none}
#r3v2-root div,#r3v2-root span,#r3v2-root svg{box-sizing:border-box}
.os{font-family:OswaldF;font-weight:700;line-height:1;text-transform:uppercase}
.bc{font-family:BarlowF;font-weight:700;text-transform:uppercase;letter-spacing:.22em;line-height:1}
.g{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}
.ctr{position:absolute;left:0;width:1080px;text-align:center}
.sh{text-shadow:0 4px 18px rgba(0,0,0,.7)}
.dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,20,34,.7),rgba(8,20,34,.5) 24%,rgba(8,20,34,0) 42%,rgba(8,20,34,0) 56%,rgba(8,20,34,.6) 76%,rgba(8,20,34,.82) 100%)}
.pill{position:absolute;display:flex;align-items:center;justify-content:center;gap:16px;background:#0D2238;color:#fff;border-radius:999px;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.pill i{display:block;width:56px;height:56px;border-radius:50%;background:#F2B33D}
.lg{font-family:OswaldF;font-weight:700;text-transform:uppercase;font-size:96px;line-height:128px;height:128px;white-space:nowrap;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.8),0 2px 5px rgba(0,0,0,.55);text-align:center}
.lg em{font-style:normal;color:#F2B33D}
.L{position:absolute;left:0;top:1356px;width:1080px;height:128px;opacity:0}
.lbl{position:absolute;text-align:left;color:#fff;font-size:36px;letter-spacing:.06em;line-height:1.05;text-shadow:0 3px 10px rgba(0,0,0,.7);width:260px}
.dimD{position:absolute;inset:0;opacity:0;background:linear-gradient(180deg,rgba(8,20,34,.42),rgba(8,20,34,0) 22%,rgba(8,20,34,0) 70%,rgba(8,20,34,.55) 88%,rgba(8,20,34,.7) 100%)}
.lab{position:absolute;left:40px;display:inline-block}
.lab .t{background:#0D2238;color:#fff;font-family:BarlowF;font-weight:700;text-transform:uppercase;font-size:64px;letter-spacing:.14em;line-height:1;padding:16px 36px 16px 40px;border-radius:16px;box-shadow:0 10px 26px rgba(0,0,0,.45);white-space:nowrap}
.lab .t b{color:#F2B33D;font-weight:700;display:inline-block}
.lab .u{height:12px;border-radius:6px;background:#F2B33D;margin-top:12px;transform-origin:0 50%;box-shadow:0 4px 10px rgba(0,0,0,.35)}
.band{position:absolute;left:0;top:1300px;width:1080px;height:620px;opacity:0;background:linear-gradient(180deg,rgba(13,34,56,0) 0%,rgba(13,34,56,.9) 9%,rgba(13,34,56,.96) 20%,#0D2238 36%)}
</style>"""

H_, J_ = "", ""
def add(h, j=""):
    global H_, J_
    H_ += h + "\n"; J_ += j + "\n"
def grp(i, a, z, inner, js):
    add(f'<div class="g" id="{i}">{inner}</div>', f'show("#{i}",{a},{z});' + js)

add('<div class="dim" id="dimF"></div><div class="dimD" id="dimD"></div>', 'tl.set("#dimF",{opacity:0},4.75);tl.set("#dimD",{opacity:1},4.75);tl.set("#dimD",{opacity:0},9.633);tl.set("#dimF",{opacity:1},16.7);')
add('<div class="band" id="band"></div>', 'tl.fromTo("#band",{opacity:0},{opacity:1,duration:0.2},9.633); tl.set("#band",{opacity:0},16.7);')

# ---------- pino Jaguare: grande no gancho -> canto sup esq (fica pequeno no meio e no CTA) ----------
add('<div class="pill os" id="pino" style="left:375px;top:210px;width:330px;height:96px;font-size:46px;transform-origin:0 0;opacity:0"><i style="width:54px;height:54px"></i>Jaguaré</div>',
    'tl.fromTo("#pino",{y:-60,opacity:0},{y:0,opacity:1,duration:0.45,ease:"back.out(2)"},0.1);'
    'tl.to("#pino",{x:-335,y:0,scale:0.65,duration:0.5,ease:"power3.inOut"},4.75);')

# ---------- GANCHO: INVESTIR / NO JAGUARE? (0.0) e etiqueta RENTABILIDADE (3.86) ----------
grp("g1", 0, 3.3,
    '<div class="os ctr sh" id="h1" style="top:316px;font-size:92px;letter-spacing:.04em">Investir</div>'
    '<div class="ctr" style="top:418px"><div id="h2" class="os" style="display:inline-block;transform:rotate(-3deg);border-radius:20px;background:#F2B33D;color:#0D2238;padding:10px 44px 16px;font-size:90px;box-shadow:0 14px 36px rgba(0,0,0,.45)">no Jaguaré?</div></div>',
    'tl.fromTo("#h1",{y:-50,opacity:0},{y:0,opacity:1,duration:0.4,ease:"back.out(2)"},0.0);'
    'tl.fromTo("#h2",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},0.22);')
grp("g1b", 3.36, 4.75,
    '<div class="ctr" style="top:330px"><div id="e1" class="os" style="display:inline-block;transform:rotate(-4deg);border-radius:20px;background:#F2B33D;color:#0D2238;padding:12px 46px 18px;font-size:90px;box-shadow:0 14px 36px rgba(0,0,0,.45)">rentabilidade</div></div>',
    'tl.fromTo("#e1",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.4)"},3.36);')

# ---------- ENTRA COMIGO (4.78) ----------
grp("g2", 4.75, 5.42,
    '<div class="ctr" style="top:310px"><div id="s1" class="os" style="display:inline-flex;align-items:center;gap:22px;transform:rotate(-4deg);border-radius:20px;background:#F2B33D;color:#0D2238;padding:14px 48px 20px;font-size:92px;box-shadow:0 14px 36px rgba(0,0,0,.45)">entra comigo'
    '<svg width="90" height="60" viewBox="0 0 90 60"><path d="M6 30 H72" stroke="#0D2238" stroke-width="12" stroke-linecap="round"/><path d="M52 8 L76 30 L52 52" stroke="#0D2238" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg></div></div>',
    'tl.fromTo("#s1",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.35,ease:"back.out(2.2)"},4.78);')

# ---------- MAPA compacto (5.4-8.2), ja preenchido ----------
def pinsvg(i, x, y):
    return (f'<svg id="{i}" width="56" height="74" viewBox="0 0 56 74" style="position:absolute;left:{x-28}px;top:{y-74}px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.5));opacity:0">'
            f'<path d="M28 74 C8 46 0 36 0 28 A28 28 0 1 1 56 28 C56 36 48 46 28 74Z" fill="#F2B33D"/><circle cx="28" cy="28" r="11" fill="#0D2238"/></svg>')
def line(i, x1, y1, x2, y2):
    return f'<line id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-opacity=".75" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round" opacity="0"/>'
def ghost(x, y):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" fill-opacity=".35"/>'
PIN1, PIN2, PIN3 = (130, 125), (470, 110), (775, 175)
LN = {"l1": (250, 205) + PIN1, "l2": (350, 205) + PIN2, "l3": (410, 236) + PIN3}
panel = (
 '<div id="mp" style="position:absolute;left:60px;top:270px;width:960px;height:300px;border-radius:36px;background:#0D2238;box-shadow:0 18px 44px rgba(0,0,0,.5);overflow:hidden">'
 '<svg width="960" height="300" style="position:absolute;left:0;top:0">'
 '<g stroke="#2F6FA8" stroke-opacity=".28" stroke-width="3"><line x1="0" y1="70" x2="960" y2="70"/><line x1="0" y1="160" x2="740" y2="160"/><line x1="0" y1="250" x2="960" y2="250"/><line x1="90" y1="0" x2="90" y2="300"/><line x1="300" y1="0" x2="300" y2="300"/><line x1="560" y1="0" x2="560" y2="300"/></g>'
 '<ellipse cx="120" cy="85" rx="140" ry="65" fill="#1E5B3A" fill-opacity=".85"/>'
 '<rect x="740" y="0" width="76" height="300" fill="#2F6FA8" fill-opacity=".75"/>'
 '<line x1="778" y1="0" x2="778" y2="300" stroke="#0D2238" stroke-opacity=".55" stroke-width="4" stroke-dasharray="22 18"/>'
 '<g stroke="#fff" stroke-opacity=".18" stroke-width="4" stroke-dasharray="14 12">' + "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}"/>' for a, b, c, d in LN.values()) + '</g>'
 + ghost(*PIN1) + ghost(*PIN2) + ghost(*PIN3)
 + "".join(line(k, *v) for k, v in LN.items()) +
 '</svg>'
 '<div class="pill os" id="mj" style="left:190px;top:205px;width:220px;height:62px;font-size:36px;gap:10px;background:#2F6FA8"><i style="width:34px;height:34px"></i>Jaguaré</div>'
 + pinsvg("pn1", *PIN1) + pinsvg("pn2", *PIN2) + pinsvg("pn3", *PIN3) +
 '<div class="lbl bc" id="lb1" style="left:175px;top:34px;opacity:0">Parque<br>Villa-Lobos</div>'
 '<div class="lbl bc" id="lb2" style="left:506px;top:30px;opacity:0">Estação<br>Villa-Lobos</div>'
 '<div class="lbl bc" id="lb3" style="left:395px;top:246px;width:330px;white-space:nowrap;opacity:0;text-align:right;color:#fff">Marginal Pinheiros</div>'
 '</div>')
def drop(i, lab, t, ln):
    x1, y1, x2, y2 = LN[ln]
    return (f'tl.fromTo("#{i}",{{y:-200,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"bounce.out"}},{t-0.1:.2f});'
            f'tl.fromTo("#{lab}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{t+0.2:.2f});'
            f'tl.set("#{ln}",{{opacity:1}},{t-0.1:.2f});'
            f'tl.fromTo("#{ln}",{{attr:{{x2:{x1},y2:{y1}}}}},{{attr:{{x2:{x2},y2:{y2}}},duration:0.4,ease:"power2.out",immediateRender:false}},{t-0.1:.2f});')
grp("g4", 5.4, 8.2, panel,
    'tl.fromTo("#mp",{y:-50,opacity:0,scale:0.94},{y:0,opacity:1,scale:1,duration:0.35,ease:"power3.out"},5.42);'
    'tl.fromTo("#mj",{scale:0},{scale:1,duration:0.3,ease:"back.out(2.4)"},5.5);'
    + drop("pn1", "lb1", 5.58, "l1") + drop("pn3", "lb3", 6.60, "l3") + drop("pn2", "lb2", 7.56, "l2"))

# ---------- rotulos de comodo (estilo Reel 2) ----------
def room(i, a, z, html, t0):
    grp(i, a, z, f'<div class="lab" style="top:610px"><div class="t" id="{i}t">{html}</div><div class="u" id="{i}u"></div></div>',
        f'tl.fromTo("#{i}t",{{x:-70,opacity:0}},{{x:0,opacity:1,duration:0.35,ease:"power3.out"}},{t0});'
        f'tl.fromTo("#{i}u",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"power3.out"}},{t0+0.15});')
room("rm1", 6.78, 8.62, "sala", 6.8)
room("rm2", 8.68, 9.6, "cozinha <b>+</b> lavanderia", 8.7)

# ---------- CTA ----------
grp("g5", 16.7, D + 0.5,
    '<div class="os ctr sh" id="c1" style="top:200px;font-size:100px">Vem falar</div>'
    '<div class="os" id="c2" style="position:absolute;left:170px;top:310px;width:740px;height:150px;background:#F2B33D;color:#0D2238;font-size:112px;border-radius:24px;display:flex;align-items:center;justify-content:center;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(0,0,0,.4)">comigo</div>'
    '<div class="ctr" style="top:482px"><div id="c4" class="bc" style="display:inline-block;background:#0D2238;color:#fff;border-radius:14px;padding:12px 34px 14px;font-size:46px;letter-spacing:.18em;box-shadow:0 10px 26px rgba(0,0,0,.45)">no <span style="color:#F2B33D">direct</span></div></div>',
    'tl.fromTo("#c1",{y:-50,opacity:0},{y:0,opacity:1,duration:0.4,ease:"back.out(2)"},16.75);'
    'tl.fromTo("#c2",{clipPath:"inset(0 100% 0 0)"},{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"},17.14);'
    'tl.to("#c2",{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"},17.5);'
    'tl.fromTo("#c4",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.35,ease:"back.out(2.4)"},17.55);')

# ---------- legenda ----------
def norm(w): return re.sub(r"[,.;:!?]", "", w.lower())
HLS = {"investimento", "rentabilidade", "villa-lobos", "norte", "sul", "comigo", "800"}
toks = [dict(t=norm(w["text"]), s=w["start"], e=w["end"]) for w in words]
PH = ("uma ótima opção|de investimento|pra você que|procura ter uma|rentabilidade|com imóveis|próximo aqui ao|parque villa-lobos|"
      "marginal pinheiros|estação villa-lobos|tendo fácil acesso|tanto sentido norte|quanto sentido sul|são apartamentos|que eu consigo|formalizar uma|proposta com|r$ 800|de entrada|vem falar comigo").split("|")
chunks = []; k = 0
for ph in PH:
    n = len(ph.split())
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
    en = D if i + 1 == len(chunks) else min(max(le + 0.3, sh + 0.9), nxt, D)
    hit = False; parts = []
    for x in c:
        if not hit and x["t"] in HLS:
            parts.append(f"<em>{x['t']}</em>"); hit = True
        else: parts.append(x["t"])
        if x["t"] in ("tanto", "quanto"): parts.append("no")
    fs = ' style="font-size:82px"' if len(re.sub("<[^>]+>", "", " ".join(parts))) > 19 else ""
    lh += f'<div class="L" id="L{i}"><div class="lg"{fs}>{" ".join(parts)}</div></div>'
    lj += f'tl.fromTo("#L{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.14,ease:"power2.out"}},{sh:.2f}); tl.set("#L{i}",{{opacity:0}},{en:.2f});'
add(lh, lj)
json.dump([dict(show=round(shows[i], 2), text=" ".join(x["t"] for x in c), n=len(" ".join(x["t"] for x in c))) for i, c in enumerate(chunks)], open(J + "/legenda-chunks.json", "w"), ensure_ascii=False, indent=1)

JS0 = """  const $ = (i) => document.getElementById(i);
  const tl = gsap.timeline({ paused: true });
  const show = (g, a, z) => { if (a <= 0) tl.set(g, { opacity: 1 }, 0); else tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: (g=="#g5"||g=="#g1b"?0.05:0.2) }, a); tl.to(g, { opacity: 0, duration: 0.2 }, z - 0.2); };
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
</body>
</html>
"""
os.makedirs(J + "/project/compositions/scenes", exist_ok=True)
open(J + f"/project/compositions/scenes/{VID}.html", "w", encoding="utf-8").write(page)

W, P, TK, DG, C_ = "fast-whoosh", "pop", "tick", "notification-ding", "coin"
snd = [(W, 0.02, -22), (P, 0.3, -26), (W, 3.34, -24), (P, 3.4, -24), (W, 4.75, -22), (W, 5.42, -26), (P, 5.73, -22), (P, 6.75, -22), (P, 7.71, -22),
       (TK, 6.8, -26), (TK, 8.7, -26), (W, 9.63, -24), (W, 12.47, -24), (C_, 15.48, -20), (W, 16.72, -22), (DG, 17.2, -20), (TK, 17.55, -26)]
json.dump([dict(file=f"assets/sfx/{f}.wav", at=round(a, 2), db=d) for f, a, d in snd], open(J + "/sfx.json", "w"))
print("ok", len(chunks), "chunks")
