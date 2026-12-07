import re, os, sys, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__))
base = open(os.path.join(HERE, "..", "atm.html"), encoding="utf-8").read().replace("\r", "")
HEAD = base[:base.index(" <!-- g1 gancho -->")]
AV = base[base.index(" <!-- AVATAR 2D -->"):base.index("</div>\n<script>")]
JS0 = base[base.index("(function () {") + len("(function () {"):base.index('  show("#g1"')]
AVJS = base[base.index("  // ---- avatar ----"):base.index("  window.__timelines")]
CSS_EXTRA = """
.a-bar{position:absolute;bottom:0;width:200px;border-radius:24px 24px 0 0;transform-origin:50% 100%}
.a-blk{position:absolute;width:200px;height:34px;border-radius:10px;background:#3ec3f0}
.a-xl{position:absolute;left:90px;width:900px;height:120px;border-radius:30px;background:rgba(13,23,36,.92);border:4px solid #e5484d}
.a-xl .n{position:absolute;left:24px;top:14px;width:90px;height:90px;border-radius:50%;background:#e5484d;font-family:Anton;font-size:64px;text-align:center;line-height:90px}
.a-xl .t{position:absolute;left:140px;top:0;line-height:120px;font-weight:900;font-size:40px;white-space:nowrap}
.a-giant{position:absolute;left:0;width:1080px;text-align:center;font-family:Anton;font-size:520px;line-height:1;color:#ffc23a;text-shadow:0 14px 50px rgba(0,0,0,.6)}
</style>"""
HEAD = HEAD.replace("</style>", CSS_EXTRA, 1)
HEAD = re.sub(r'\n <div style="position:absolute;right:40px;top:36px;[^\n]*FEITO COM IA</div>', '', HEAD)
HEAD = re.sub(r'\n <div style="position:absolute;right:36px;top:1856px;[^\n]*</div>', '', HEAD)
HEAD = re.sub(r'\n <div style="position:absolute;left:0;top:1560px;[^\n]*</div>', '', HEAD)
assert "FEITO COM IA" not in HEAD and "móveis" not in HEAD

def page(vid, dur, html, js, point, wow, smile):
    av = AVJS
    av = re.sub(r"  point\(.*\n", "  " + " ".join(f"point({a}, {b});" for a, b in point) + "\n", av, count=1)
    av = re.sub(r"  wow\(.*\n", "  " + " ".join(f"wow({a}, {b});" for a, b in wow) + "\n", av, count=1)
    av = av.replace("58.0", str(smile)).replace("t: 60, duration: 60", f"t: {dur}, duration: {dur}")
    blinks = ", ".join(f"{t:.1f}" for t in [2.4 + i * 3.4 for i in range(int(dur / 3.4))])
    av = re.sub(r"\[2\.4, 5\.9.*?\]\.forEach", f"[{blinks}].forEach", av)
    h = HEAD.replace('data-composition-id="atm"', f'data-composition-id="{vid}"').replace('data-duration="60"', f'data-duration="{dur}"')
    h = h.replace('id="atm-template"', f'id="{vid}-template"').replace("<title>ATM FX</title>", f"<title>{vid}</title>")
    return h + html + "</div>\n<script>\n(function () {" + JS0 + js + f'  window.__timelines["{vid}"] = tl;\n}})();\n</script>\n</template>\n</body></html>\n'

# ---------- shared components ----------
def big(i, top, size, inner): return f'<div class="a-big" id="{i}" style="top:{top}px;font-size:{size}px">{inner}</div>'
def pill(i, left, top, txt, fs=42, bg=None):
    st = f";background:{bg};color:#fff" if bg else ""
    return f'<div class="a-pill" id="{i}" style="left:{left}px;top:{top}px;font-size:{fs}px{st}">{txt}</div>'

ICON = {
 "pool": '<g fill="none" stroke="#3ec3f0" stroke-width="10" stroke-linecap="round"><path d="M10 70 q15 -15 30 0 t30 0 t30 0 t30 0"/><path d="M10 100 q15 -15 30 0 t30 0 t30 0 t30 0"/></g><circle cx="95" cy="30" r="14" fill="#ffc23a"/>',
 "gym": '<g fill="#3ec3f0"><rect x="20" y="30" width="22" height="60" rx="6"/><rect x="98" y="30" width="22" height="60" rx="6"/><rect x="4" y="42" width="16" height="36" rx="5"/><rect x="120" y="42" width="16" height="36" rx="5"/></g><rect x="42" y="54" width="56" height="12" fill="#ffc23a"/>',
 "pet": '<g fill="#3ec3f0"><ellipse cx="70" cy="82" rx="30" ry="24"/><circle cx="32" cy="48" r="13"/><circle cx="56" cy="26" r="13"/><circle cx="84" cy="26" r="13"/><circle cx="108" cy="48" r="13"/></g>',
 "toy": '<g fill="#3ec3f0"><rect x="10" y="60" width="50" height="50" rx="8"/><rect x="80" y="60" width="50" height="50" rx="8" fill="#ffc23a"/><rect x="45" y="8" width="50" height="50" rx="8"/></g>'}
def tiles(p, items, top=300):
    out = []
    for k, (ic, tx, _) in enumerate(items):
        x = 80 if k % 2 == 0 else 560; y = top + (k // 2) * 340
        out.append(f'<div class="a-tile" id="{p}t{k}" style="left:{x}px;top:{y}px"><div class="ic"><svg width="140" height="120" viewBox="0 0 140 120" style="display:block;margin:0 auto">{ICON[ic]}</svg></div><div class="tx">{tx}</div></div>')
    js = "".join(f'pop("#{p}t{k}", {t});' for k, (_, _, t) in enumerate(items))
    return "".join(out), js

def mapg(p, pins):  # pins: (label, minutes, t)
    pos = [(230, 250, 230, 380), (850, 290, 850, 420), (780, 770, 780, 900)]
    svg = '<svg width="1080" height="1200" style="position:absolute;left:0;top:0"><circle cx="540" cy="620" r="240" fill="none" stroke="#3ec3f0" stroke-width="3" stroke-dasharray="10 14" opacity=".6"/><circle cx="540" cy="620" r="430" fill="none" stroke="#3ec3f0" stroke-width="3" stroke-dasharray="10 14" opacity=".35"/>'
    html, js = "", ""
    for k, (lb, m, t) in enumerate(pins):
        x, y, lx, ly = pos[k]
        svg += f'<line id="{p}l{k}" x1="540" y1="620" x2="{lx}" y2="{ly}" stroke="#ffc23a" stroke-width="8" stroke-dasharray="400" stroke-dashoffset="400"/>'
        html += f'<div class="a-pin" id="{p}p{k}" style="left:{x}px;top:{y}px"><div class="dot"></div><div class="t"><span id="{p}n{k}">0</span> MIN</div><div class="s">{lb}</div></div>'
        js += f'tl.to("#{p}l{k}", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.4 }}, {t}); tl.from("#{p}p{k}", {{ y: -200, opacity: 0, duration: 0.45, ease: "bounce.out" }}, {t}+0.2); count($("{p}n{k}"), {m}, {t}+0.3, 0.6, Math.round);'
    svg += "</svg>"
    html = svg + f'<div id="{p}mc" style="position:absolute;left:390px;top:580px;width:300px;height:80px;border-radius:999px;background:#3ec3f0;color:#0d1724;font-weight:900;font-size:34px;text-align:center;line-height:80px">ATMOSFERA</div>' + html
    return html, f'pop("#{p}mc", {pins[0][2]}-0.1);' + js

def cury(p, t):
    html = f'''<div id="{p}cu" style="position:absolute;left:90px;top:240px;width:900px;height:560px">
   <div class="a-card" style="left:0;top:0;width:900px;height:560px;border-color:#ffc23a"></div>
   <div class="a-big" style="left:0;top:50px;width:900px;font-size:130px">É <span class="a-am">CURY</span></div>
   <div class="a-lbl" style="left:0;top:220px;width:900px;font-size:44px;color:#fff"><span id="{p}c1">0</span>× Prêmio Ademi</div>
   <div class="a-lbl" style="left:0;top:300px;width:900px;font-size:44px;color:#fff"><span id="{p}c2">0</span>× Top Imobiliário</div>
   <div class="a-lbl" style="left:0;top:380px;width:900px;font-size:44px;color:#fff"><span id="{p}c3">0</span>× Master Imobiliário</div>
   </div>'''
    js = f'pop("#{p}cu", {t}); count($("{p}c1"), 15, {t}+0.5, 0.8, Math.round); count($("{p}c2"), 30, {t}+0.9, 0.8, Math.round); count($("{p}c3"), 14, {t}+1.3, 0.8, Math.round);'
    return html, js

def cta(p, t, sub, extra=""):
    html = f'''{big(p+"a", 140, 120, "COMENTA")}
  <div id="{p}b" style="position:absolute;left:110px;top:290px;width:860px;height:190px;border-radius:50px;background:#3ec3f0;color:#0d1724;font-family:Anton;font-size:140px;text-align:center;line-height:190px">ATMOSFERA</div>
  <div id="{p}t" style="position:absolute;left:180px;top:470px;width:0;height:0;border-left:50px solid transparent;border-right:20px solid transparent;border-top:60px solid #3ec3f0"></div>
  <div class="a-lbl" id="{p}c" style="left:40px;top:580px;width:1000px;font-size:38px;color:#fff;white-space:normal">{sub}</div>{extra}'''
    js = f'''tl.from("#{p}a", {{ y: -100, opacity: 0, duration: 0.35, ease: "back.out(2)" }}, {t});
  tl.from(["#{p}b", "#{p}t"], {{ scale: 0, opacity: 0, duration: 0.45, ease: "back.out(2.6)" }}, {t}+0.45);
  tl.to("#{p}b", {{ scale: 1.06, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {t}+1.1);
  tl.from("#{p}c", {{ opacity: 0, y: 30, duration: 0.3 }}, {t}+1.2);'''
    return html, js

def grp(i, a, z, inner, js):
    return f' <div class="a-g" id="{i}">{inner}</div>\n', f'show("#{i}", {a}, {z});' + js + "\n"

def headline(i, a, z, lines, extra_html="", extra_js=""):
    # lines: (top, size, inner, t)
    html, js = "", ""
    for k, (top, size, inner, t) in enumerate(lines):
        html += big(f"{i}h{k}", top, size, inner)
        js += f'tl.from("#{i}h{k}", {{ scale: {2.0 if k == 0 else 0.4}, opacity: 0, duration: 0.35, ease: "back.out(2)" }}, {t});'
    return grp(i, a, z, html + extra_html, js + extra_js)

VIDEOS = {}

# ================= V1 =================
def v1():
    D = 55.0; H = []; J = []
    def add(x): H.append(x[0]); J.append(x[1])
    add(headline("a1", 0, 7.7, [(150, 130, 'ALUGUEL <span class="a-am">+</span>', 0.1), (300, 130, 'PARCELA?', 1.2)],
        pill("a1p", 290, 470, "ninguém aguenta", 46, "#e5484d") + pill("a1q", 260, 470, "faz essa conta comigo"),
        'tl.fromTo("#a1p", {scale:0}, {scale:1, duration:0.3, ease:"back.out(3)"}, 3.3); tl.to("#a1p", {x:12, duration:0.05, yoyo:true, repeat:7}, 3.7); tl.to("#a1p", {opacity:0, duration:0.15}, 5.3); tl.set("#a1q", {opacity:0}, 0); tl.fromTo("#a1q", {opacity:0, y:40}, {opacity:1, y:0, duration:0.3}, 5.45);'))
    # scoreboard
    sb = '''<div class="a-card" style="left:60px;top:120px;width:960px;height:860px"></div>
    <div class="a-big" style="top:150px;font-size:70px"><span style="color:#e5484d">ALUGUEL</span> × <span class="a-cy">SEU APÊ</span></div>
    <div id="sbh" class="a-lbl" style="left:0;top:250px;width:1080px;font-size:40px;color:#fff">HOJE</div>
    <div style="position:absolute;left:160px;top:320px;width:760px;height:560px;border-bottom:6px solid #cfe0f2">
      <div class="a-bar" id="sbr" style="left:80px;height:420px;background:#e5484d"></div>
      <div id="sbrx" style="position:absolute;left:60px;top:120px;width:240px;height:16px;background:#fff;border-radius:8px;transform:rotate(-35deg);transform-origin:0 50%"></div>
      <div class="a-bar" id="sbf" style="left:80px;height:420px;background:#3ec3f0"></div>
      <div id="sbe" style="position:absolute;left:480px;bottom:0;width:200px;height:300px"></div>
      <div class="a-lbl" id="sbrl" style="left:30px;top:580px;width:300px;font-size:32px;color:#e5484d">ALUGUEL</div>
      <div class="a-lbl" id="sbfl" style="left:30px;top:580px;width:300px;font-size:32px;color:#3ec3f0">FINANCIAMENTO</div>
      <div class="a-lbl" id="sbel" style="left:430px;top:580px;width:300px;font-size:30px;color:#3ec3f0">entrada parcelada</div>
      <svg id="sbk" width="160" height="90" viewBox="0 0 160 90" style="position:absolute;left:300px;top:150px"><circle cx="40" cy="45" r="32" fill="none" stroke="#ffc23a" stroke-width="14"/><rect x="68" y="38" width="86" height="14" rx="7" fill="#ffc23a"/><rect x="128" y="38" width="12" height="34" fill="#ffc23a"/><rect x="104" y="38" width="12" height="26" fill="#ffc23a"/></svg>
    </div>
    <div id="sbs" style="position:absolute;left:140px;top:380px;width:800px;height:300px;transform:rotate(-6deg)"><div style="position:absolute;inset:0;border:14px solid #ffc23a;border-radius:30px;background:rgba(13,23,36,.95)"></div>
      <div class="a-big a-am" style="left:0;top:40px;width:800px;font-size:120px">TROCA,</div><div class="a-big" style="left:0;top:160px;width:800px;font-size:110px">NÃO SOMA!</div></div>'''
    js = '''tl.from("#sbr", {scaleY:0, duration:0.6, ease:"back.out(1.5)"}, 8.4);
    tl.set(["#sbrx","#sbf","#sbfl","#sbel","#sbk","#sbs"], {opacity:0}, 0);
    tl.call(()=>{$("sbh").textContent="HOJE";}, null, 7.8); tl.call(()=>{$("sbh").textContent="DURANTE A OBRA";}, null, 11.3); tl.call(()=>{$("sbh").textContent="NA ENTREGA DA CHAVE";}, null, 17.8);
    tl.call(()=>{$("sbh").textContent="HOJE";}, null, 11.29); tl.call(()=>{$("sbh").textContent="DURANTE A OBRA";}, null, 17.79);
    tl.to("#sbel", {opacity:1, duration:0.3}, 13.0);
    const e=$("sbe"); for(let i=0;i<5;i++){const b=document.createElement("div"); b.className="a-blk"; b.style.bottom=(i*42)+"px"; b.style.opacity="0"; e.appendChild(b); tl.fromTo(b,{scale:0,opacity:0},{scale:1,opacity:1,duration:0.25,ease:"back.out(3)", immediateRender:false}, 13.2+i*0.35);}
    tl.to("#sbk", {opacity:1, duration:0.2}, 19.4); tl.fromTo("#sbk", {rotation:-90}, {rotation:0, duration:0.5, ease:"back.out(2)", immediateRender:false}, 19.4);
    tl.to("#sbrx", {opacity:1, duration:0.2}, 21.2); tl.to(["#sbr","#sbrl"], {opacity:0, y:120, duration:0.5}, 21.6); tl.to("#sbrx", {opacity:0, duration:0.2}, 21.9);
    tl.to("#sbe", {opacity:0, duration:0.4}, 21.6); tl.to("#sbel", {opacity:0, duration:0.3}, 21.6);
    tl.to(["#sbf","#sbfl"], {opacity:1, duration:0.1}, 22.4); tl.fromTo("#sbf", {scaleY:0}, {scaleY:1, duration:0.6, ease:"back.out(1.5)", immediateRender:false}, 22.4);
    tl.to("#sbs", {opacity:1, duration:0.05}, 24.65); tl.fromTo("#sbs", {scale:3}, {scale:1, duration:0.3, ease:"power4.in", immediateRender:false}, 24.65);'''
    add(grp("a2", 7.7, 27.3, sb, js))
    add(headline("a3", 27.3, 35.3, [(150, 120, 'ESSA <span class="a-cy">COZINHA</span>', 29.9)],
        big("a3x", 150, 120, 'VARANDA <span class="a-cy">PRO VERDE</span>') + big("a3y", 150, 110, 'QUARTO DAS <span class="a-cy">CRIANÇAS</span>'),
        'tl.set(["#a3x","#a3y"],{opacity:0},0); tl.to("#a3h0",{opacity:0,duration:0.15},31.0); tl.fromTo("#a3x",{opacity:0,x:900},{opacity:1,x:0,duration:0.35,ease:"power3.out",immediateRender:false},31.1); tl.to("#a3x",{opacity:0,duration:0.15},33.2); tl.fromTo("#a3y",{opacity:0,x:-900},{opacity:1,x:0,duration:0.35,ease:"power3.out",immediateRender:false},33.3);'))
    th, tj = tiles("a4", [("pool", "Piscina", 35.4), ("gym", "Academia", 36.4), ("pet", "Pet place", 37.0)])
    add(grp("a4", 35.3, 39.3, th, tj))
    mh, mj = mapg("a5", [("USP", 5, 39.9), ("UNIP", 3, 41.6)])
    add(grp("a5", 39.3, 43.3, mh, mj))
    ch, cj = cury("a6", 43.4); add(grp("a6", 43.3, 47.9, ch, cj))
    ch, cj = cta("a7", 47.95, "que eu faço a SUA conta, de graça, no direct"); add(grp("a7", 47.9, D + 0.2, ch, cj))
    return D, "".join(H), "".join(J), [(5.4, 7.6), (29.8, 34.9), (39.9, 42.9), (47.95, 50.5)], [(1.2, 2.3), (3.3, 4.5), (24.65, 26.0), (31.1, 32.3)], 51.5

# ================= V2 =================
def v2():
    D = 54.0; H = []; J = []
    def add(x): H.append(x[0]); J.append(x[1])
    lock = '''<svg id="b1k" width="300" height="340" viewBox="0 0 300 340" style="position:absolute;left:390px;top:300px"><path id="b1s" d="M80 150 V95 a70 70 0 0 1 140 0 V150" fill="none" stroke="#ffc23a" stroke-width="30"/><rect x="40" y="150" width="220" height="180" rx="30" fill="#ffc23a"/><circle cx="150" cy="230" r="24" fill="#0d1724"/><rect x="140" y="240" width="20" height="50" fill="#0d1724"/></svg>'''
    add(headline("b1", 0, 8.95, [(140, 110, 'APÊ A <span class="a-cy">5 MIN DA USP</span>', 0.1), (690, 80, 'TEM UMA COISA QUE<br><span class="a-am">NINGUÉM ESPERA</span>', 2.6)],
        lock + pill("b1p", 200, 260, "as 3 coisas que mais me surpreenderam", 38),
        'tl.from("#b1k",{scale:0,duration:0.4,ease:"back.out(2.5)"},1.6); tl.to("#b1k",{rotation:8,duration:0.08,yoyo:true,repeat:9},3.4); tl.set("#b1p",{opacity:0},0); tl.to(["#b1k","#b1h1"],{opacity:0,duration:0.2},4.6); tl.fromTo("#b1p",{opacity:0,scale:0},{opacity:1,scale:1,duration:0.35,ease:"back.out(2.5)",immediateRender:false},4.8);'))
    def num(i, a, z, n, t, lines, ex_h="", ex_j=""):
        h = f'<div class="a-giant" id="{i}n" style="top:60px">{n}</div>' + "".join(big(f"{i}l{k}", top, size, inner) for k, (top, size, inner, _) in enumerate(lines))
        j = f'tl.fromTo("#{i}n",{{scale:3,opacity:0,rotation:-20}},{{scale:1,opacity:1,rotation:0,duration:0.4,ease:"back.out(2)"}},{t}); tl.to("#{i}n",{{scale:0.3,x:-430,y:-185,duration:0.4,ease:"power3.inOut"}},{t}+1.0);'
        j += "".join(f'tl.from("#{i}l{k}",{{x:900,opacity:0,duration:0.35,ease:"power3.out"}},{tt});' for k, (_, _, _, tt) in enumerate(lines))
        return grp(i, a, z, h + ex_h, j + ex_j)
    add(num("b2", 8.95, 17.1, "3", 9.0, [(170, 120, 'A <span class="a-cy">COZINHA</span>', 10.2), (320, 70, 'corredor iluminado · tudo à mão', 11.8)]))
    add(num("b3", 17.1, 27.23, "2", 17.15, [(170, 110, 'QUARTO DAS <span class="a-cy">CRIANÇAS</span>', 18.3), (320, 70, 'cabe a família inteira', 21.6), (440, 70, '+ casal com espaço', 23.9)]))
    conf = '<div id="b4cf" style="position:absolute;left:540px;top:300px"></div>'
    add(num("b4", 27.23, 36.4, "1", 28.6, [(170, 120, '<span class="a-am">O SEGREDO:</span>', 29.4), (320, 120, 'A <span class="a-cy">VARANDA</span>', 30.0), (470, 70, 'de frente pro verde ☕', 31.0)],
        conf, 'const cf=$("b4cf"),cc=["#ffc23a","#fff","#3ec3f0","#e85d1a"]; for(let i=0;i<40;i++){const p=document.createElement("div"); p.style.cssText="position:absolute;width:22px;height:12px;border-radius:3px;opacity:0;background:"+cc[i%4]; cf.appendChild(p); const a=rnd()*6.28,d=200+rnd()*330; tl.fromTo(p,{x:0,y:0,opacity:1,rotation:0},{x:Math.cos(a)*d,y:Math.sin(a)*d*0.7+160,rotation:rnd()*720,opacity:0,duration:1.4,ease:"power2.out",immediateRender:false},30.0);}'))
    th, tj = tiles("b5", [("pool", "Piscinas", 37.6), ("gym", "Academia", 39.6), ("pet", "Pet place", 40.6), ("toy", "Brinquedoteca", 41.4)])
    add(grp("b5", 36.4, 42.97, big("b5a", 130, 110, 'E O <span class="a-cy">CONDOMÍNIO?</span>') + th, tj))
    mh, mj = mapg("b6", [("UNIP", 3, 43.3), ("USP", 5, 44.8), ("Parque Villa-Lobos", 9, 46.2)])
    add(grp("b6", 42.97, 48.2, mh, mj))
    ch, cj = cta("b7", 48.25, "que eu te mando o tour completo"); add(grp("b7", 48.2, D + 0.2, ch, cj))
    return D, "".join(H), "".join(J), [(10.2, 12.5), (18.3, 20.5), (29.4, 32.5), (43.0, 47.0), (48.25, 50.5)], [(1.6, 2.7), (9.0, 10.0), (17.15, 18.2), (28.6, 29.8)], 50.5

# ================= V3 =================
def v3():
    D = 56.0; H = []; J = []
    def add(x): H.append(x[0]); J.append(x[1])
    add(headline("c1", 0, 4.76, [(150, 120, '<span style="color:#e5484d">3 ERROS</span> QUE TE', 0.1), (290, 120, 'PRENDEM NO <span class="a-am">ALUGUEL</span>', 1.2)]))
    def erro(i, a, z, n, t, txt, tfix, fix, ex_h="", ex_j=""):
        h = f'''<div class="a-xl" id="{i}x" style="top:140px"><div class="n">{n}</div><div class="t" style="font-size:36px">{txt}</div></div>
        <svg id="{i}X" width="200" height="200" viewBox="0 0 200 200" style="position:absolute;left:905px;top:150px;width:110px;height:110px"><path d="M30 30 L170 170 M170 30 L30 170" stroke="#e5484d" stroke-width="34" stroke-linecap="round"/></svg>
        <div id="{i}ok" style="position:absolute;left:90px;top:300px;width:900px;min-height:120px;border-radius:30px;background:rgba(13,23,36,.92);border:4px solid #33d17a;padding:24px 30px;box-sizing:border-box;font-weight:800;font-size:38px;line-height:1.3"><span style="color:#33d17a;font-family:Anton;font-size:44px">✓ VERDADE: </span>{fix}</div>'''
        j = f'tl.from("#{i}x",{{x:-1000,duration:0.4,ease:"power3.out"}},{t}); tl.fromTo("#{i}X",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power4.in"}},{t}+0.9); tl.to("#{i}x",{{borderColor:"#555",opacity:0.75,duration:0.3}},{tfix}); tl.from("#{i}ok",{{y:80,opacity:0,duration:0.4,ease:"back.out(2)"}},{tfix});'
        return grp(i, a, z, h + ex_h, j + ex_j)
    add(erro("c2", 4.76, 15.55, 1, 4.8, "Esperar juntar a entrada inteira", 8.9, "na planta, a entrada pode ser parcelada durante a obra",
        ''))
    gauge = '''<div style="position:absolute;left:190px;top:470px;width:700px;height:70px;border-radius:35px;background:#1d3b5c;overflow:hidden"><div id="c3f" style="width:30%;height:100%;background:#33d17a;transform-origin:0 50%"></div></div>
    <div class="a-lbl" style="left:190px;top:555px;width:700px;font-size:34px;color:#fff">parcela ≤ <span id="c3n">0</span>% da renda</div>'''
    add(erro("c3", 15.55, 27.82, 2, 15.6, "Achar que não cabe na renda", 19.8, "a parcela não pode passar de 30% da renda",
        gauge, 'tl.from("#c3f",{scaleX:0,duration:1.0,ease:"power2.out"},21.0); count($("c3n"),30,21.0,1.0,Math.round); tl.from("#c3f",{opacity:0,duration:0.1},20.9);'))
    mh, mj = mapg("c4m", [("UNIP", 3, 32.3), ("USP", 5, 34.2), ("Parque Villa-Lobos", 9, 35.8)])
    add(erro("c4", 27.82, 38.3, 3, 27.85, "Comprar longe de tudo", 31.6, "aqui é tudo perto",
        f'<div id="c4w" style="position:absolute;left:0;top:200px;width:1080px;height:1200px">{mh}</div>',
        'tl.set("#c4w",{opacity:0},0); tl.to(["#c4x","#c4X","#c4ok"],{opacity:0,duration:0.2},32.1); tl.to("#c4w",{opacity:1,duration:0.2},32.1);' + mj))
    add(headline("c5", 38.3, 45.24, [(150, 120, 'E O <span class="a-cy">APÊ?</span>', 38.3)],
        pill("c5a", 230, 320, "✓ varanda pro verde", 44) + pill("c5b", 170, 410, "✓ quarto com beliche", 44) + pill("c5c", 250, 500, "✓ lazer completo", 44),
        'pop("#c5a",40.0); pop("#c5b",41.6); pop("#c5c",43.8);'))
    ch, cj = cury("c6", 45.3); add(grp("c6", 45.24, 50.2, ch, cj))
    ch, cj = cta("c7", 50.25, "que eu vejo se cabe pra você"); add(grp("c7", 50.2, D + 0.2, ch, cj))
    return D, "".join(H), "".join(J), [(8.9, 11.0), (19.8, 22.0), (32.3, 36.5), (50.25, 52.5)], [(1.2, 2.3), (5.7, 6.8), (16.5, 17.6), (28.75, 29.9), (40.0, 41.2)], 52.5

# ================= V4 =================
def v4():
    D = 56.0; H = []; J = []
    def add(x): H.append(x[0]); J.append(x[1])
    T = 'position:absolute;left:80px;width:920px;text-align:center;'
    def sub(i, top, txt, col="#3ec3f0"):
        return f'<div id="{i}" style="{T}top:{top}px;font-family:Montserrat;font-weight:800;font-size:44px;letter-spacing:4px;color:{col}">{txt}</div>'
    # (a) duelo - estilo B
    duel = sub("d1t", 230, "QUEM COBRA MENOS?") + '''
      <div class="a-big" id="d1a" style="left:80px;top:330px;width:440px;font-size:220px;color:#e5484d">12%</div>
      <div class="a-big" id="d1b" style="left:560px;top:330px;width:440px;font-size:220px;color:#33d17a">4%</div>
      <div class="a-lbl" id="d1al" style="left:80px;top:590px;width:440px;font-size:36px">BANCO</div>
      <div class="a-lbl" id="d1bl" style="left:560px;top:590px;width:440px;font-size:36px">AQUI</div>'''
    add(grp("d1", 0, 9.27, duel, 'tl.from("#d1t",{y:-40,opacity:0,duration:0.3},0.1); tl.from(["#d1a","#d1al"],{scale:0,opacity:0,duration:0.4,ease:"back.out(2)"},1.0); tl.to("#d1a",{x:10,duration:0.05,yoyo:true,repeat:11},1.5); tl.from(["#d1b","#d1bl"],{scale:0,opacity:0,duration:0.4,ease:"back.out(2.5)"},5.2);'))
    # (b) grafico - regua do A: numero 24px acima da barra
    base = 690; hr = 250; hg = 84; ns = 110
    chart = sub("d2t", 230, "JUROS AO ANO") + f'''
      <div style="position:absolute;left:230px;top:{base}px;width:620px;height:5px;background:#cfe0f2"></div>
      <div class="a-bar" id="d2r" style="left:270px;top:{base-hr}px;bottom:auto;height:{hr}px;width:220px;background:#e5484d"></div>
      <div class="a-big" id="d2rn" style="left:230px;top:{base-hr-24-ns}px;width:300px;font-size:{ns}px">12%</div>
      <div class="a-bar" id="d2g" style="left:590px;top:{base-hg}px;bottom:auto;height:{hg}px;width:220px;background:#33d17a"></div>
      <div class="a-big" id="d2gn" style="left:550px;top:{base-hg-24-ns}px;width:300px;font-size:{ns}px">~4%</div>
      <div class="a-lbl" style="left:230px;top:{base+20}px;width:300px;font-size:36px;color:#fff">BANCO</div>
      <div class="a-lbl" style="left:550px;top:{base+20}px;width:300px;font-size:36px;color:#fff">PROGRAMA CAIXA</div>
      <div id="d2s" style="position:absolute;left:150px;top:330px;width:780px;height:300px;transform:rotate(-5deg)"><div style="position:absolute;inset:0;border:12px solid #ffc23a;border-radius:30px;background:#0d1724"></div>
        <div class="a-big a-am" style="left:0;top:40px;width:780px;font-size:150px">1/3 DO JURO</div><div class="a-lbl" style="left:0;top:210px;width:780px;font-size:40px;color:#fff">muda tudo na parcela</div></div>'''
    add(grp("d2", 9.27, 26.9, chart, 'tl.from("#d2t",{y:-40,opacity:0,duration:0.3},9.3); tl.from("#d2r",{scaleY:0,duration:0.7,ease:"back.out(1.4)"},10.6); tl.from("#d2rn",{y:60,opacity:0,duration:0.4},11.0); tl.from("#d2g",{scaleY:0,duration:0.7,ease:"back.out(1.4)"},16.6); tl.from("#d2gn",{y:60,opacity:0,duration:0.4},17.0); tl.set("#d2s",{opacity:0},0); tl.to(["#d2t","#d2r","#d2rn","#d2g","#d2gn"],{opacity:0.15,duration:0.2},21.7); tl.to("#d2s",{opacity:1,duration:0.05},21.8); tl.fromTo("#d2s",{scale:3},{scale:1,duration:0.3,ease:"power4.in",immediateRender:false},21.8);'))
    # tour
    add(grp("d3", 26.9, 37.17, sub("d3t", 230, "E OLHA O APÊ") + pill("d3a", 380, 310, "cozinha", 44) + pill("d3b", 280, 400, "varanda pro verde", 44) + pill("d3c", 250, 490, "quarto com beliche", 44) + pill("d3d", 190, 580, "piscina · academia · pet", 44) + pill("d3e", 330, 670, "5 min da USP", 44, "#3ec3f0"),
        'tl.from("#d3t",{y:-40,opacity:0,duration:0.3},26.95); pop("#d3a",28.6); pop("#d3b",29.6); pop("#d3c",31.4); pop("#d3d",33.8); pop("#d3e",37.0);'))
    # natal + calendario (sem cabecalho, com respiro)
    xmas = '''<svg id="d4tr" width="300" height="372" viewBox="0 0 420 520" style="position:absolute;left:390px;top:300px">
      <g id="d4tree"><polygon points="210,20 330,200 90,200" fill="#1f9d55"/><polygon points="210,110 370,330 50,330" fill="#1f9d55"/><polygon points="210,220 400,470 20,470" fill="#1f9d55"/><rect x="185" y="470" width="50" height="45" fill="#7a4a21"/>
      <circle cx="170" cy="260" r="16" fill="#ffc23a"/><circle cx="260" cy="320" r="16" fill="#e5484d"/><circle cx="200" cy="400" r="16" fill="#3ec3f0"/><circle cx="300" cy="420" r="16" fill="#ffc23a"/><circle cx="130" cy="410" r="16" fill="#e5484d"/><polygon points="210,0 222,30 252,30 228,48 236,78 210,60 184,78 192,48 168,30 198,30" fill="#ffc23a"/></g>
      <g id="d4bld"><rect x="110" y="60" width="200" height="455" rx="10" fill="#2c5a86"/>''' + "".join(f'<rect x="{130 + c * 62}" y="{90 + r * 58}" width="38" height="36" rx="5" fill="#ffd27a"/>' for r in range(7) for c in range(3)) + '''</g></svg>
    <div id="d4c" style="position:absolute;left:310px;top:330px;width:460px;height:300px;border-radius:30px;background:#fff;color:#0d1724;text-align:center;overflow:hidden">
      <div style="height:34px;background:#e5484d"></div>
      <div id="d4m1" style="position:absolute;left:0;top:80px;width:460px;font-family:Anton;font-size:140px;line-height:1">DEZ/26</div>
      <div id="d4m2" style="position:absolute;left:0;top:80px;width:460px;font-family:Anton;font-size:140px;line-height:1;color:#1f9d55">JAN/27</div></div>'''
    add(grp("d4", 37.17, 49.16, sub("d4h", 230, "VENDAS ABERTAS") + xmas + pill("d4p", 270, 690, "natal com a planta na mão", 40),
        'tl.from("#d4h",{y:-40,opacity:0,duration:0.3},39.85); tl.set(["#d4bld","#d4c","#d4m2"],{opacity:0},0); tl.from("#d4tr",{scale:0,duration:0.5,ease:"back.out(2)"},42.9); pop("#d4p",43.4); tl.to("#d4tree",{opacity:0,duration:0.4},45.6); tl.to("#d4bld",{opacity:1,duration:0.4},45.6); tl.from("#d4bld",{scaleY:0,transformOrigin:"50% 100%",duration:0.5},45.6); tl.to(["#d4tr","#d4p"],{opacity:0,duration:0.2},46.7); tl.to("#d4c",{opacity:1,duration:0.2},46.8); tl.to("#d4m1",{rotationX:90,opacity:0,duration:0.35},47.6); tl.to("#d4m2",{opacity:1,duration:0.01},47.9); tl.from("#d4m2",{rotationX:-90,duration:0.35},47.9);'))
    ch, cj = cta("d5", 49.2, "e garanta sua simulação antes da virada", '')
    add(grp("d5", 49.16, D + 0.2, '<div style="position:absolute;left:0;top:90px;width:1080px;height:1000px">' + ch + '</div>', cj))
    return D, "".join(H), "".join(J), [(4.45, 7.4), (26.95, 30.5), (49.2, 51.5)], [(1.0, 2.2), (5.2, 6.4), (21.8, 23.0), (45.6, 46.7), (47.9, 49.0)], 52.5

for vid, fn in [("se4", v4)]:
    D, H, J, P, W, S = fn()
    n = vid[-1]
    amp = open(os.path.expanduser(f"~/Downloads/editonny/2026-11-06-serie/v{n}/amp.txt")).read().strip()
    h = page(vid, D, H, J, P, W, S).replace('"__AMP__"', '"' + amp + '"')
    open(os.path.join(HERE, f"{vid}.html"), "w", encoding="utf-8").write(h)
    print(vid, D, len(h))

# ---- SFX map from the timeline ----
import glob
for vid, fn in [("se4", v4)]:
    D, H, J, P, W, S = fn()
    snd = []
    for a in re.findall(r'show\("#\w+", ([\d.]+),', J):
        if float(a) > 0.5: snd.append(dict(file="assets/sfx/fast-whoosh.wav", at=float(a), db=-20))
    for a in re.findall(r'pop\("#\w+", ?([\d.]+)', J): snd.append(dict(file="assets/sfx/pop.wav", at=float(a) + 0.2, db=-22))
    for a in re.findall(r'\{scale:3[^}]*\}[^)]*\), ?([\d.]+)\)', J): snd.append(dict(file="assets/sfx/dull-thud.wav", at=float(a) + 0.3, db=-18))
    for a in re.findall(r'count\(\$\("\w+"\), ?[\d.]+, ?([\d.+]+),', J):
        try: snd.append(dict(file="assets/sfx/tick.wav", at=round(eval(a), 2), db=-24))
        except Exception: pass
    cta_t = max(float(x) for x in re.findall(r'show\("#\w+", ([\d.]+),', J))
    snd.append(dict(file="assets/sfx/notification-ding.wav", at=cta_t + 0.5, db=-18))
    snd = [s for s in snd if s["at"] < D - 0.3]
    json.dump(snd, open(os.path.join(HERE, f"{vid}.sfx.json"), "w"))
    print(vid, "sfx", len(snd))
