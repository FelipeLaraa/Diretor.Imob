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
