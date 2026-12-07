import os, re, json, sys
HERE = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(HERE, "sc3.py"), encoding="utf-8").read().replace("\r", "")
exec(s[:s.index("# =============== 3 ERROS")])
exec(open(os.path.join(HERE, "pvseg.py"), encoding="utf-8").read())
st, D = starts()
def S(k): return round(st[k], 2)

def blueprint(t0, t1):
    # planta tecnica se desenhando (estilo Lemo blueprint), paleta Atmosfera
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#7fd0ff" stroke-opacity=".13"/>' for x in range(0, 1081, 60)) + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#7fd0ff" stroke-opacity=".13"/>' for y in range(0, 1921, 60))
    walls = ["M140 330 H940 V860 H140 Z", "M560 330 V620", "M140 620 H420", "M500 620 H940", "M760 620 V860", "M380 620 V860"]
    P = "".join(f'<path class="bw" d="{d}" fill="none" stroke="#eaf6ff" stroke-width="{8 if i == 0 else 5}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>' for i, d in enumerate(walls))
    dims = '<path class="bw" d="M140 300 H940 M140 288 V312 M940 288 V312" fill="none" stroke="#3ec3f0" stroke-width="3" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
    lab = "".join(f'<div class="bc bl" style="position:absolute;left:{x}px;top:{y}px;font-size:38px;letter-spacing:3px;color:#bfe6ff">{t}</div>' for x, y, t in [(250, 450, "QUARTO"), (680, 450, "SALA"), (190, 720, "QUARTO"), (510, 720, "COZINHA"), (790, 720, "VARANDA")])
    bl = "".join(f'<div id="cb{k}" style="position:absolute;left:{340+k*105}px;top:1045px;width:92px;height:90px;border-radius:12px;background:#3ec3f0"></div>' for k in range(5))
    key = '<svg id="ck" width="170" height="80" viewBox="0 0 300 140" style="position:absolute;left:870px;top:1050px;filter:drop-shadow(0 0 14px rgba(255,194,58,.8))"><circle cx="60" cy="70" r="44" fill="none" stroke="#ffc23a" stroke-width="20"/><rect x="100" y="60" width="185" height="20" rx="10" fill="#ffc23a"/><rect x="245" y="60" width="18" height="48" rx="4" fill="#ffc23a"/><rect x="210" y="60" width="18" height="36" rx="4" fill="#ffc23a"/></svg>'
    h = f'<svg width="1080" height="1920" style="position:absolute;left:0;top:0">{grid}{P}{dims}</svg>' + lab + strap("c0", "Na planta") + '<div class="bc" id="c1" style="position:absolute;left:340px;top:960px;font-size:60px;color:#fff">ENTRADA EM PARCELAS</div>' + bl + key
    j = WIPE("#c0", t0 + .05) + f'tl.to(".bw",{{attr:{{"stroke-dashoffset":0}},duration:1.0,stagger:0.22,ease:"power1.inOut"}},{t0+.1}); tl.from(".bl",{{opacity:0,duration:.3,stagger:.15}},{t0+1.2});' + WIPE("#c1", 13.75) + "".join(f'tl.from("#cb{k}",{{scale:0,duration:.25,ease:"back.out(3)"}},{14.3+k*.4});' for k in range(5)) + 'tl.from("#ck",{x:120,opacity:0,duration:.4,ease:"back.out(2)"},17.5);'
    return h, j

def white(t0):
    # maquete branca com luz projetada (estilo Lemo white-model): torres isometricas
    def tower(i, cx, base, floors, fh=30, w=125):
        o = ""
        for f in range(floors):
            y = base - f * fh
            lit = "#3ec3f0" if f % 4 == 1 else "#f3f3f1"
            o += f'<g class="fl{i}"><polygon points="{cx-w},{y-w*.5} {cx},{y} {cx},{y-fh+3} {cx-w},{y-w*.5-fh+3}" fill="{"#c9d4dc" if lit=="#f3f3f1" else "#2a9fd0"}"/><polygon points="{cx},{y} {cx+w},{y-w*.5} {cx+w},{y-w*.5-fh+3} {cx},{y-fh+3}" fill="{"#8f9fac" if lit=="#f3f3f1" else "#1f7fa8"}"/></g>'
        y = base - floors * fh + 3
        o += f'<polygon class="rf{i}" points="{cx},{y} {cx+w},{y-w*.5} {cx},{y-w} {cx-w},{y-w*.5}" fill="#f3f3f1"/>'
        return o
    plinth = '<polygon points="540,1010 1010,775 540,540 70,775" fill="#16314a" stroke="#3ec3f0" stroke-opacity=".5" stroke-width="2"/>'
    svg = f'<svg width="1080" height="1100" style="position:absolute;left:0;top:0">{plinth}{tower(0,380,860,14)}{tower(1,690,860,17)}</svg>'
    h = svg + '<div class="os" id="i1" style="position:absolute;left:0;top:1040px;width:1080px;text-align:center;font-size:170px;color:#ffc23a">CURY</div><div class="bc" id="i2" style="position:absolute;left:60px;top:1235px;width:960px;text-align:center;font-size:58px;color:#fff">UMA DAS MAIS PREMIADAS DO PAÍS</div>'
    j = ""
    for i, d in ((0, 0), (1, .35)):
        j += f'tl.from(".fl{i}",{{opacity:0,y:-40,duration:.12,stagger:.06}},{t0+.1+d}); tl.from(".rf{i}",{{opacity:0,y:-40,duration:.2}},{t0+1.1+d});'
    j += 'tl.fromTo("#i1",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.in",immediateRender:false},53.1); tl.set("#i1",{opacity:0},0);' + 'tl.set("#i2",{opacity:0},0); tl.to("#i2",{opacity:1,duration:.01},53.93);' + WIPE("#i2", 53.93)
    return h, j

P = []
h = '<div class="blk os" id="a1" style="left:80px;top:300px;width:780px;height:190px;background:#e5484d;color:#fff;font-size:150px;white-space:nowrap">3 ERROS</div>' + strap("a0", "que te prendem no aluguel") + tag("a2", 80, 505, "o 2º é o mais importante", 44)
P.append(grp("a", 0, S(2), h, WIPE("#a1", 1.1) + WIPE("#a0", 2.4) + 'pop("#a2",5.5);'))
eh, ej = errbox("b", 1, "ESPERAR JUNTAR A ENTRADA INTEIRA", 300, 7.3, "dá pra parcelar até a chave", 12.46, 450)
P.append(grp("b", S(2), S(3), eh, ej))
P.append(grp("c", S(3), S(4), *blueprint(S(3), S(4))))
eh = '<div class="err" id="de" style="top:240px"><div class="os" style="margin-left:20px;width:80px;height:80px;border-radius:50%;background:#e5484d;color:#fff;font-size:56px;display:flex;align-items:center;justify-content:center">2</div><div class="bc" style="margin-left:22px;font-size:52px;color:#fff">ACEITAR O JURO DO BANCO</div></div>' + '<div class="blk os" id="d1" style="left:80px;top:370px;width:300px;height:130px;background:#e5484d;color:#fff;font-size:110px">12%</div><div class="bc" id="d2" style="position:absolute;left:400px;top:410px;font-size:52px;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.8)">NO FINANCIAMENTO</div>'
P.append(grp("d", S(4), S(6), eh, WIPE("#de", 18.3) + WIPE("#d1", 20.75) + 'tl.set("#d2",{opacity:0},0); tl.to("#d2",{opacity:1,duration:.2},22.3);'))
bars = strap("e0", "Juros ao ano") + '<div class="bc" id="e1" style="position:absolute;left:80px;top:320px;font-size:46px;color:#fff">BANCO · FINANCIAMENTO COMUM</div><div id="e2" style="position:absolute;left:80px;top:375px;width:760px;height:66px;background:#e5484d;transform-origin:0 50%"></div><div class="os" id="e3" style="position:absolute;left:860px;top:372px;font-size:70px;color:#fff">12%</div><div class="bc" id="e4" style="position:absolute;left:80px;top:470px;font-size:46px;color:#fff">CAIXA · MINHA CASA MINHA VIDA</div><div id="e5" style="position:absolute;left:80px;top:525px;width:253px;height:66px;background:#3ec3f0;transform-origin:0 50%"></div>' + tag("e6", 80, 620, "quem ganha até 6 salários", 46)
sh, sj = stamp("e7", "1/3", "DO JURO DO BANCO", 29.6, 760, 170, 58)
ph = '<div class="blk os" id="e8" style="left:220px;top:340px;width:640px;height:170px;background:#1d6fd6;color:#fff;font-size:120px">PARCELA</div><svg id="e9" width="120" height="150" viewBox="0 0 120 150" style="position:absolute;left:480px;top:530px"><path d="M60 10 V130 M15 90 L60 135 L105 90" fill="none" stroke="#ffc23a" stroke-width="18" stroke-linecap="round"/></svg>'
ej = WIPE("#e0", S(6)) + WIPE("#e1", S(6) + .1) + f'tl.from("#e2",{{scaleX:0,duration:.6,ease:"power2.out"}},{S(6)+.2}); tl.from("#e3",{{opacity:0,duration:.2}},{S(6)+.7});' + 'tl.set(["#e4","#e5"],{opacity:0},0); tl.to("#e4",{opacity:1,duration:.1},25.0); tl.to("#e5",{opacity:1,duration:.01},25.4); tl.from("#e5",{scaleX:0,duration:.5,ease:"power2.out"},25.4); pop("#e6",26.45); tl.to(["#e0","#e1","#e2","#e3","#e4","#e5","#e6"],{opacity:0,duration:.2},29.3);' + sj + 'tl.to("#e7",{opacity:0,duration:.2},31.9); tl.set(["#e8","#e9"],{opacity:0},0); tl.to("#e8",{opacity:1,duration:.01},32.1);' + WIPE("#e8", 32.1) + 'tl.to("#e9",{opacity:1,duration:.1},33.1); tl.fromTo("#e9",{y:-40},{y:20,duration:.4,yoyo:true,repeat:1,immediateRender:false},33.1);'
P.append(grp("e", S(6), S(10), bars + sh + ph, ej))
eh = '<div class="err" id="fe" style="top:300px"><div class="os" style="margin-left:20px;width:80px;height:80px;border-radius:50%;background:#e5484d;color:#fff;font-size:56px;display:flex;align-items:center;justify-content:center">3</div><div class="bc" style="margin-left:22px;font-size:52px;color:#fff">COMPRAR LONGE DE TUDO</div></div>'
P.append(grp("f", S(10), S(11), eh, WIPE("#fe", 34.3)))
mh, mj = metro("gm", [("UNIP", "3 MIN", 38.45), ("USP", "5 MIN", 40.33), ("VILLA-LOBOS", "9 MIN", 42.6)], S(11) + .2, "Tudo perto")
P.append(grp("g", S(11), S(12), mh, mj))
P.append(grp("h", S(12), S(15), strap("h0", "E o apê?") + tag("h1", 80, 330, "varanda pro verde") + tag("h2", 80, 430, "quarto com beliche") + tag("h3", 80, 530, "lazer completo"), WIPE("#h0", S(12) + .05) + 'pop("#h1",46.41); pop("#h2",47.66); pop("#h3",49.97);'))
P.append(grp("i", S(15), S(16), *white(S(15))))
vh = strap("j0", "Vendas abertas") + '<div class="blk os" id="j1" style="left:80px;top:330px;width:700px;height:170px;background:#1d6fd6;color:#fff;font-size:120px">NOVEMBRO</div>'
P.append(grp("j", S(16), S(17), vh, WIPE("#j0", S(16) + .05) + WIPE("#j1", 57.7)))
ch, cj = cta("k", 59.5, "QUAL ERRO VOCÊ ESTÁ COMETENDO?", 61.0, "que eu vejo se cabe pra você", D)
P.append(grp("k", S(17), D + .2, ch, cj))
build("pv", D, P)
