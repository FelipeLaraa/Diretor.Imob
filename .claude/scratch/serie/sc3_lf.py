import os, re, json, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "gen.py"), encoding="utf-8").read().replace("\r", "")
exec(src[:src.index("# ================= V1")])
FONTS = """@font-face{font-family:Oswald;src:url("assets/fonts/Oswald.ttf") format("truetype");font-weight:200 700;font-display:block}
@font-face{font-family:Barlow;src:url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype");font-weight:700;font-display:block}
@font-face{font-family:Barlow;src:url("assets/fonts/BarlowCondensed-ExtraBold.ttf") format("truetype");font-weight:800;font-display:block}
.os{font-family:Oswald;font-weight:700;line-height:1;text-transform:uppercase}
.bc{font-family:Barlow;font-weight:800;line-height:1;text-transform:uppercase}
.strap{position:absolute;left:80px;top:236px;background:#0d1724;color:#fff;font-family:Barlow;font-weight:800;font-size:40px;letter-spacing:2px;padding:8px 18px;text-transform:uppercase;border-left:10px solid #3ec3f0}
.blk{position:absolute;display:flex;align-items:center;justify-content:center;overflow:hidden}
.tag{position:absolute;background:#ffc23a;color:#0d1724;font-family:Barlow;font-weight:800;font-size:50px;border-radius:999px;padding:8px 30px;white-space:nowrap;text-transform:uppercase}
.err{position:absolute;left:80px;width:920px;height:110px;background:rgba(13,23,36,.94);border-left:14px solid #e5484d;display:flex;align-items:center}
.ok{position:absolute;left:80px;width:920px;background:rgba(13,23,36,.94);border-left:14px solid #33d17a;padding:18px 24px;box-sizing:border-box;font-family:Barlow;font-weight:800;font-size:46px;color:#fff;text-transform:uppercase;line-height:1.1}
</style>"""
WIPE = lambda sel, t: f'tl.fromTo("{sel}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"power3.out"}},{t});'
def strap(i, txt): return f'<div class="strap" id="{i}">{txt}</div>'
def tag(i, x, y, txt, fs=50, bg=None): return f'<div class="tag" id="{i}" style="left:{x}px;top:{y}px;font-size:{fs}px{";background:"+bg+";color:#fff" if bg else ""}">{txt}</div>'
def stamp(i, top_txt, sub, t, w=760, fs=170, sfs=52):
    h = f'''<div id="{i}" style="position:absolute;left:{(1080-w)//2}px;top:320px;width:{w}px;height:320px;transform:rotate(-4deg)">
  <div style="position:absolute;inset:0;border:12px solid #ffc23a;border-radius:26px;background:#0d1724"></div>
  <div class="bc" style="position:absolute;left:0;top:30px;width:{w}px;text-align:center;font-size:{fs}px;color:#ffc23a">{top_txt}</div>
  <div class="bc" style="position:absolute;left:0;top:225px;width:{w}px;text-align:center;font-size:{sfs}px;color:#fff">{sub}</div></div>'''
    return h, f'tl.fromTo("#{i}",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"power4.in"}},{t});'
def metro(p, st, t0, title="Tudo perto"):
    # st: (nome, min, t)
    n = len(st) + 1; xs = [120 + k * (810 // (n - 1)) for k in range(n)]
    h = strap(p + "0", title) + f'<svg width="1080" height="800" style="position:absolute;left:0;top:0"><line id="{p}l" x1="120" y1="470" x2="{xs[-1]}" y2="470" stroke="#3ec3f0" stroke-width="22" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900"/></svg>'
    j = WIPE(f"#{p}0", t0) + f'tl.to("#{p}l",{{attr:{{"stroke-dashoffset":0}},duration:1.2,ease:"power1.inOut"}},{t0});'
    allst = [("ATMOSFERA", None, t0)] + st
    for k, (nm, mi, tt) in enumerate(allst):
        x = xs[k]; b = k == 0; r = 34 if b else 24
        h += f'<div id="{p}s{k}" style="position:absolute;left:{x-r}px;top:{470-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;background:#fff;border:{12 if b else 10}px solid {"#ffc23a" if b else "#3ec3f0"};box-sizing:border-box"></div>'
        h += f'<div class="bc" id="{p}n{k}" style="position:absolute;left:{x-150}px;top:{380 if k%2 else 525}px;width:300px;text-align:center;font-size:52px;color:{"#ffc23a" if b else "#fff"}">{nm}</div>'
        if mi: h += f'<div class="os" id="{p}m{k}" style="position:absolute;left:{x-150}px;top:{525 if k%2 else 320}px;width:300px;text-align:center;font-size:60px;color:#3ec3f0">{mi}</div>'
        j += f'tl.from("#{p}s{k}",{{scale:0,duration:0.3,ease:"back.out(3)"}},{tt}); tl.from("#{p}n{k}",{{opacity:0,y:20,duration:0.25}},{tt}+0.1);' + (f'tl.from("#{p}m{k}",{{opacity:0,y:20,duration:0.25}},{tt}+0.15);' if mi else "")
    return h, j
def cta(p, t_q, q, t_c, sub, D):
    h = (f'<div class="os" id="{p}q" style="position:absolute;left:60px;top:240px;width:960px;text-align:center;font-size:84px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">{q}</div>' if q else "") + f'''
 <div class="os" id="{p}1" style="position:absolute;left:0;top:240px;width:1080px;text-align:center;font-size:96px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">COMENTA</div>
 <div class="blk os" id="{p}2" style="left:140px;top:350px;width:800px;height:160px;background:#1d6fd6;color:#fff;font-size:120px;border-radius:24px">ATMOSFERA</div>
 <div class="bc" id="{p}3" style="position:absolute;left:60px;top:530px;width:960px;text-align:center;font-size:46px;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.7)">{sub}</div>'''
    j = 'tl.set(["#%s1","#%s2","#%s3"],{opacity:0},0);' % (p, p, p)
    if q: j += f'tl.from("#{p}q",{{y:-60,opacity:0,duration:0.35,ease:"back.out(2)"}},{t_q}); tl.to("#{p}q",{{opacity:0,duration:0.2}},{t_c-0.2});'
    j += f'tl.to(["#{p}1","#{p}2","#{p}3"],{{opacity:1,duration:0.01}},{t_c}); tl.from("#{p}1",{{y:-60,opacity:0,duration:0.35,ease:"back.out(2)"}},{t_c});' + WIPE(f"#{p}2", t_c + 0.3) + f'tl.to("#{p}2",{{scale:1.05,duration:0.35,yoyo:true,repeat:5,ease:"sine.inOut"}},{t_c+0.8}); tl.from("#{p}3",{{opacity:0,y:30,duration:0.3}},{t_c+0.9});'
    return h, j

def build(vid, D, parts):
    H = "".join(p[0] for p in parts); JS = "".join(p[1] for p in parts)
    h = page(vid, D, H, JS, [], [], 0).replace("</style>", FONTS, 1).replace('"__AMP__"', '""')
    open(os.path.join(HERE, vid + ".html"), "w", encoding="utf-8").write(h)
    snd = []
    for a in re.findall(r'show\("#\w+", ([\d.]+),', JS):
        if float(a) > 0.5: snd.append(dict(file="assets/sfx/fast-whoosh.wav", at=float(a), db=-22))
    for a in re.findall(r'pop\("#\w+",\s?([\d.]+)\)', JS): snd.append(dict(file="assets/sfx/pop.wav", at=float(a) + 0.2, db=-24))
    for a in re.findall(r'\{scale:3,opacity:0\},\{scale:1,opacity:1,duration:0.3,ease:"power4.in"\},([\d.]+)\)', JS): snd.append(dict(file="assets/sfx/dull-thud.wav", at=float(a) + 0.3, db=-18))
    for a in re.findall(r'clipPath:"inset\(0 0% 0 0\)",duration:0.35,ease:"power3.out"\},([\d.]+)\)', JS): snd.append(dict(file="assets/sfx/tick.wav", at=float(a) + 0.1, db=-28))
    json.dump([x for x in snd if x["at"] < D - 0.3], open(os.path.join(HERE, vid + ".sfx.json"), "w"))
    print(vid, D, len(h), len(snd))

def errbox(p, n, txt, top, t, fix, tfix, ftop):
    h = f'<div class="err" id="{p}e" style="top:{top}px"><div class="os" style="margin-left:20px;width:80px;height:80px;border-radius:50%;background:#e5484d;color:#fff;font-size:56px;display:flex;align-items:center;justify-content:center">{n}</div><div class="bc" style="margin-left:22px;font-size:48px;color:#fff">{txt}</div></div>'
    h += f'<svg id="{p}x" width="90" height="90" viewBox="0 0 200 200" style="position:absolute;left:900px;top:{top+10}px"><path d="M30 30 L170 170 M170 30 L30 170" stroke="#e5484d" stroke-width="34" stroke-linecap="round"/></svg>'
    h += f'<div class="ok" id="{p}o" style="top:{ftop}px"><span style="color:#33d17a">✓ </span>{fix}</div>'
    j = WIPE(f"#{p}e", t) + f'tl.fromTo("#{p}x",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power4.in"}},{t+0.8}); tl.set("#{p}o",{{opacity:0}},0); tl.to("#{p}o",{{opacity:1,duration:0.01}},{tfix});' + WIPE(f"#{p}o", tfix) + f'tl.to("#{p}e",{{opacity:0.55,duration:0.3}},{tfix});'
    return h, j

# =============== 3 ERROS ===============
def erros():
    D = json.load(open(os.path.expanduser("~/Downloads/editonny/2026-11-09-erros/dur.json")))["dur"]; P = []
    h = '<div class="blk os" id="a1" style="left:80px;top:310px;width:780px;height:220px;background:#e5484d;color:#fff;font-size:170px;white-space:nowrap">3 ERROS</div>' + strap("a0", "que te prendem no aluguel") + tag("a2", 80, 560, "o 2º é o mais importante", 46)
    h = h.replace('class="strap" id="a0"', 'class="strap" id="a0" style="top:236px"')
    P.append(grp("a", 0, 8.0, h, WIPE("#a1", 1.8) + WIPE("#a0", 3.0) + 'pop("#a2",5.6);'))
    P.append(grp("b", 8.0, 19.0, *errbox("b", 1, "ESPERAR JUNTAR A ENTRADA INTEIRA", 300, 8.05, "na planta, a entrada é parcelada até a chave", 13.3, 450)))
    gh, gj = errbox("c", 2, "ACHAR QUE NÃO CABE NA RENDA", 300, 19.1, "a parcela não passa de 30% da renda", 24.1, 450)
    gh += '<div id="ctr" style="position:absolute;left:80px;top:610px;width:920px;height:70px;background:#1d3b5c;border-radius:35px;overflow:hidden"><div id="cf" style="width:30%;height:100%;background:#33d17a;transform-origin:0 50%"></div></div><div class="os" id="cn" style="position:absolute;left:80px;top:690px;width:920px;text-align:center;font-size:56px;color:#33d17a">0% DA RENDA</div>'
    gj += 'tl.set(["#cf","#cn","#ctr"],{opacity:0},0); tl.to(["#cf","#cn","#ctr"],{opacity:1,duration:0.01},26.6); tl.from("#cf",{scaleX:0,duration:0.9,ease:"power2.out"},26.6); count($("cn"),30,26.6,0.9,(v)=>"ATÉ "+Math.round(v)+"% DA RENDA");'
    P.append(grp("c", 19.0, 30.5, gh, gj))
    eh, ej = errbox("d", 3, "COMPRAR LONGE DE TUDO", 300, 30.6, "aqui é tudo perto", 33.0, 450)
    mh, mj = metro("dm", [("UNIP", "3 MIN", 34.75), ("USP", "5 MIN", 36.6), ("VILLA-LOBOS", "9 MIN", 38.8)], 34.0, "Tudo perto")
    P.append(grp("d", 30.5, 42.1, eh + f'<div id="dw" style="position:absolute;left:0;top:0;width:1080px;height:800px">{mh}</div>', ej + 'tl.set("#dw",{opacity:0},0); tl.to(["#de","#dx","#do"],{opacity:0,duration:0.2},33.8); tl.to("#dw",{opacity:1,duration:0.2},33.9);' + mj))
    P.append(grp("e", 42.1, 48.8, strap("e0", "E o apê?") + tag("e1", 80, 330, "varanda pro verde") + tag("e2", 80, 430, "quarto com beliche") + tag("e3", 80, 530, "lazer completo"), WIPE("#e0", 42.15) + 'pop("#e1",42.85); pop("#e2",44.1); pop("#e3",46.4);'))
    sh, sj = stamp("f1", "CURY", "uma das mais premiadas do país", 48.85, 760, 190)
    P.append(grp("f", 48.8, 53.5, sh, sj))
    ch, cj = cta("g", 53.55, "QUAL ERRO VOCÊ ESTÁ COMETENDO?", 55.9, "que eu vejo se cabe pra você", D)
    P.append(grp("g", 53.5, D + 0.2, ch, cj))
    build("erros", D, P)

# =============== UM DIA (curto e longo) ===============
def umdia(vid, T):
    D = json.load(open(os.path.expanduser(f"~/Downloads/editonny/2026-11-09-{vid}/dur.json")))["dur"]; P = []
    # relogio fixo (caption-news) + luz do dia
    clk = '<div id="ck" style="position:absolute;right:80px;top:236px;background:#ffc23a;color:#0d1724;padding:6px 18px" class="os"><span id="ckt" style="font-size:56px">06:30</span></div>'
    tint = '<div id="tn" style="position:absolute;inset:0;background:rgba(255,190,90,.14);mix-blend-mode:multiply"></div>'
    cj = 'tl.from("#ck",{scale:0,duration:0.3,ease:"back.out(3)"},0.2);'
    for t, txt in [(T["cafe"], "07:00"), (T["sai"], "07:40"), (T["tarde"], "18:00"), (T["fds"], "SÁBADO")]:
        cj += f'tl.call(()=>{{$("ckt").textContent="{txt}";}},null,{t}); tl.fromTo("#ck",{{rotationX:90}},{{rotationX:0,duration:0.3,immediateRender:false}},{t});'
    cj += f'tl.to("#tn",{{backgroundColor:"rgba(255,230,180,.0)",duration:2}},{T["sai"]}); tl.to("#tn",{{backgroundColor:"rgba(60,80,160,.22)",duration:1.5}},{T["tarde"]}); tl.to("#tn",{{backgroundColor:"rgba(255,230,180,.0)",duration:1}},{T["fds"]}); tl.to("#ck",{{opacity:0,duration:0.3}},{T["troca"]});'
    P.append((tint + clk, cj))
    P.append(grp("a", 0, T["verde"] + 0.6, strap("a0", "Um dia morando aqui"), WIPE("#a0", 0.3)))
    P.append(grp("b", T["verde"] + 0.6, T["kids"], tag("b1", 80, 330, "vista pro verde") + tag("b2", 80, 430, "café na mão"), f'pop("#b1",{T["verde"]+0.6}); pop("#b2",{T["cafe"]});'))
    P.append(grp("c", T["kids"], T["sai"], strap("c0", "Quarto das crianças") + tag("c1", 80, 330, "com beliche"), WIPE("#c0", T["kids"]) + f'pop("#c1",{T["bel"]});'))
    mh, mj = metro("dm", [("USP", "5 MIN", T["usp"]), ("UNIP", "3 MIN", T["unip"])], T["sai"] + 0.3, "Indo pra aula")
    P.append(grp("d", T["sai"], T["tarde"], mh, mj))
    P.append(grp("e", T["tarde"], T["fds"], strap("e0", "Fim da tarde") + tag("e1", 80, 330, "brinquedoteca") + tag("e2", 80, 430, "academia"), WIPE("#e0", T["tarde"]) + f'pop("#e1",{T["brinq"]}); pop("#e2",{T["acad"]});'))
    P.append(grp("f", T["fds"], T["troca"], strap("f0", "Fim de semana") + tag("f1", 80, 330, "piscina") + tag("f2", 80, 430, "Parque Villa-Lobos · 9 min", 50, "#1d6fd6"), WIPE("#f0", T["fds"]) + f'pop("#f1",{T["pisc"]}); pop("#f2",{T["vl"]});'))
    th = strap("g0", "A parcela fica no lugar do aluguel") + '<div class="os" id="g1" style="position:absolute;left:80px;top:330px;font-size:120px;color:#e5484d;text-decoration:line-through">ALUGUEL</div><div class="os" id="g2" style="position:absolute;left:80px;top:470px;font-size:120px;color:#33d17a">PARCELA</div>'
    sh, sj = stamp("g3", "TROCA,", "NÃO SOMA", T["tns"], 700, 150, 80)
    P.append(grp("g", T["troca"], T["troca_end"], th + sh, WIPE("#g0", T["troca"] + 0.2) + f'tl.from("#g1",{{x:-600,opacity:0,duration:0.35}},{T["troca"]+0.8}); tl.from("#g2",{{x:600,opacity:0,duration:0.35}},{T["troca"]+2.4}); tl.to(["#g0","#g1","#g2"],{{opacity:0,duration:0.2}},{T["tns"]-0.2});' + sj))
    if "ent" in T:
        bl = "".join(f'<div id="hb{k}" style="position:absolute;left:{80+k*150}px;top:420px;width:130px;height:110px;border-radius:16px;background:#3ec3f0"></div>' for k in range(5))
        key = '<svg id="hk" width="200" height="94" viewBox="0 0 300 140" style="position:absolute;left:830px;top:428px;filter:drop-shadow(0 0 16px rgba(255,194,58,.8))"><circle cx="60" cy="70" r="44" fill="none" stroke="#ffc23a" stroke-width="20"/><rect x="100" y="60" width="185" height="20" rx="10" fill="#ffc23a"/><rect x="245" y="60" width="18" height="48" rx="4" fill="#ffc23a"/><rect x="210" y="60" width="18" height="36" rx="4" fill="#ffc23a"/></svg>'
        hh = strap("h0", "Sem esperar a entrada inteira") + '<div class="bc" id="hl" style="position:absolute;left:80px;top:350px;font-size:44px;color:#fff">ENTRADA PARCELADA ATÉ A CHAVE</div>' + bl + key + tag("ht1", 80, 600, "fácil") + tag("ht2", 300, 600, "rápido") + tag("ht3", 560, 600, "simples")
        hj = WIPE("#h0", T["ent"]) + WIPE("#hl", T["parc"]) + "".join(f'tl.from("#hb{k}",{{scale:0,duration:0.25,ease:"back.out(3)"}},{T["parc"]+0.3+k*0.35});' for k in range(5)) + f'tl.from("#hk",{{x:120,opacity:0,duration:0.4,ease:"back.out(2)"}},{T["chave"]}); pop("#ht1",{T["facil"]}); pop("#ht2",{T["rapido"]}); pop("#ht3",{T["simples"]});'
        P.append(grp("h", T["troca_end"], T["cury"], hh, hj))
    P.append(grp("i", T["cury"], T["cta"], strap("i0", "Atmosfera · Cury"), WIPE("#i0", T["cury"])))
    ch, cj2 = cta("k", T["cta"], "GOSTOU DESSE DIA?", T["com"], "que eu te mostro se cabe no seu bolso", D)
    P.append(grp("k", T["cta"], D + 0.2, ch, cj2))
    build(vid, D, P)

which = sys.argv[1:] or ["erros", "umdia", "surpresas"]
if "erros" in which: erros()
if "umdia" in which:
    umdia("umdia", dict(verde=4.4, cafe=7.3, kids=10.3, bel=13.6, sai=16.0, usp=18.5, unip=20.6, tarde=22.9, brinq=25.4, acad=27.6, fds=28.9, pisc=30.2, vl=31.9, troca=34.9, tns=40.45, troca_end=42.1, cury=42.1, cta=43.9, com=44.9))
if "surpresas" in which:
    umdia("surpresas", dict(verde=4.0, cafe=7.6, kids=10.9, bel=13.6, sai=15.6, usp=18.4, unip=20.7, tarde=22.3, brinq=24.7, acad=26.4, fds=27.9, pisc=29.1, vl=31.3, troca=34.5, tns=39.0, troca_end=40.9, ent=41.1, parc=45.7, chave=48.9, facil=50.6, rapido=51.6, simples=52.6, cury=53.4, cta=55.4, com=56.75))
