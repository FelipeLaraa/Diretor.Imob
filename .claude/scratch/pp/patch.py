import re, glob, os
d = glob.glob("/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/pp")[0]
p = d + "/pscene.py"
s = open(p, encoding="utf-8").read()

def rep(a, b, cnt=1):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b, cnt)

# dim / vinheta
rep('tl.set("#dimA",{opacity:0},16.16); tl.set("#dimA",{opacity:1},27.66)', 'tl.set("#dimA",{opacity:0},10.71); tl.set("#dimA",{opacity:1},27.66)')
rep('<div class="cine" id="cine"></div>', '<div class="cine" id="cine"></div><div class="cine" id="vig" style="background:radial-gradient(ellipse at 50% 30%,rgba(0,0,0,0) 25%,rgba(0,0,0,.6) 100%)"></div>')
rep("'tl.set(\"#cine\",{opacity:1},21.17);", "'tl.set(\"#vig\",{opacity:1},10.71); tl.set(\"#vig\",{opacity:0},16.16); tl.set(\"#cine\",{opacity:1},21.17);")

# F1 rotulo
rep('id="r1" style="top:250px;font-size:40px;', 'id="r1" style="top:246px;font-size:56px;letter-spacing:.22em;')
rep('id="t1" style="top:310px;', 'id="t1" style="top:336px;')
# lancamento
rep('<div class="bc" style="font-size:40px;margin-top:14px;color:#f3eee2">lançamento', '<div class="bc" style="font-size:56px;letter-spacing:.22em;margin-top:14px;color:#f3eee2">lançamento')
# F3 mapa
a = s.index('grp("g3"'); b = s.index("# ---------- F4 planta")
s = s[:a] + '''grp("g3", 10.6, 16.1,
    '<svg width="1080" height="700" style="position:absolute;left:0;top:0;overflow:visible"><defs><filter id="ds" x="-20%" y="-50%" width="140%" height="200%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity=".4"/></filter></defs>'
    '<line id="m_l" x1="90" y1="440" x2="970" y2="440" stroke="#f3eee2" stroke-width="14" stroke-linecap="round" stroke-dasharray="880" stroke-dashoffset="880" filter="url(#ds)"/>'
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

''' + s[b:]
# F4 planta
a = s.index('grp("g4"'); b = s.index("# ---------- F5 lista")
s = s[:a] + '''grp("g4", 16.3, 21.0,
    '<div id="pl" style="position:absolute;left:60px;top:190px;width:960px;height:690px;border-radius:40px;background:#fff url(assets/planta.jpg) center/cover;box-shadow:0 18px 44px rgba(44,63,34,.35)"></div>'
    '<div style="position:absolute;left:260px;top:906px;display:flex;gap:18px">'
    '<div class="tag tagv" id="p1" style="position:relative;font-size:44px;padding:12px 30px">1 e 2 dorms</div>'
    '<div class="tag" id="p2" style="position:relative;font-size:44px;padding:12px 30px">terraço</div>'
    '<div class="tag tagv" id="p3" style="position:relative;font-size:44px;padding:12px 30px">suíte</div></div>',
    'tl.fromTo("#pl",{clipPath:"inset(0% 0% 100% 0% round 40px)"},{clipPath:"inset(0% 0% 0% 0% round 40px)",duration:1.2,ease:"power2.inOut"},16.48);'
    'pop("#p1",17.04); pop("#p2",18.58); pop("#p3",20.08);')

''' + s[b:]
# F5
rep('id="h5" style="top:200px;font-size:34px;', 'id="h5" style="top:196px;font-size:56px;letter-spacing:.22em;')
rep('''    j5 += f'tl.fromTo("#i{k}",{{y:120,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},{t});'
    if k >= 1: j5 += f'tl.to("#i{k-1}",{{y:-118,scale:0.457,opacity:0.38,duration:0.4,ease:"power3.out"}},{t});'
    if k >= 2: j5 += f'tl.to("#i{k-2}",{{y:-200,opacity:0,duration:0.3}},{t});'
''', '''    j5 += f'tl.fromTo("#i{k}",{{y:50,opacity:0}},{{y:0,opacity:1,duration:0.25,ease:"power3.out"}},{t});'
    if k >= 1: j5 += f'tl.to("#i{k-1}",{{y:-135,scale:0.457,opacity:0.38,duration:0.25,ease:"power3.out"}},{t-0.12:.2f});'
    if k >= 2: j5 += f'tl.to("#i{k-2}",{{y:-215,opacity:0,duration:0.15}},{t-0.14:.2f});'
''')
# F6
rep('id="n1" style="top:230px;font-size:40px;', 'id="n1" style="top:226px;font-size:56px;letter-spacing:.22em;')
rep('id="pin" width="120" height="150" viewBox="0 0 120 150" style="position:absolute;left:480px;top:300px;', 'id="pin" width="120" height="150" viewBox="0 0 120 150" style="position:absolute;left:480px;top:310px;')
rep('id="n2" style="top:480px;', 'id="n2" style="top:490px;')
# CTA
rep('top:560px;font-size:54px', 'top:560px;font-size:64px')

# legenda: unidades
a = s.index("chunks = []; cur = []"); b = s.index("CREME = ")
s = s[:a] + '''GLUE = [("barra", "funda"), ("palmeiras-barra", "funda"), ("parque", "das", "perdizes"), ("água", "branca"), ("pet", "place"), ("beach", "tennis")]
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
''' + s[b:]
rep('''lh += f'<div class="L" id="L{i}"><div class="lg{" d" if dark else ""}">{txt}</div></div>\'''', '''nch = len(" ".join(x["t"] for x in c)); fsz = 104 if nch <= 16 else int(104 * 16 / nch)
    lh += f'<div class="L" id="L{i}"><div class="lg{" d" if dark else ""}" style="font-size:{fsz}px">{txt}</div></div>\'''')
open(p, "w", encoding="utf-8").write(s)

# pcut
p = d + "/pcut.py"
s = open(p, encoding="utf-8").read()
rep('(10.71, "g10", None, "blur")', '(10.71, "musgo", None, "")')
rep('if k == "creme":', 'if k in ("creme", "musgo"):')
rep('color=c=0xefe9dc:s=1080x1920:r=30', 'color=c={"0xefe9dc" if k=="creme" else "0x2c3f22"}:s=1080x1920:r=30')
rep('"-f", "lavfi", "-i", f"color', '"-f", "lavfi", "-i", f"color')
for a_, b_ in [("23.01", "23.06"), ("23.95", "24.0"), ("24.55", "24.6"), ("25.41", "25.46"), ("26.17", "26.22")]:
    rep(f"({a_},", f"({b_},")
open(p, "w", encoding="utf-8").write(s)
print("patched")
