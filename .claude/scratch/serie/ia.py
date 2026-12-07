import os, re, json, sys
HERE = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(HERE, "sc3.py"), encoding="utf-8").read().replace("\r", "")
exec(s[:s.index("# =============== 3 ERROS")])
DEC_PLANS = {}

def rank(p, n, txt, t):
    h = f'<div id="{p}r" style="position:absolute;left:80px;top:300px;display:flex;align-items:center"><div class="os" style="width:150px;height:150px;border-radius:50%;background:#ffc23a;color:#0d1724;font-size:100px;display:flex;align-items:center;justify-content:center">{n}</div><div class="os" style="margin-left:30px;font-size:110px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">{txt}</div></div>'
    return h, f'tl.from("#{p}r",{{x:-700,opacity:0,duration:0.4,ease:"power3.out"}},{t});'

def bar(i, top, w, col, txt, fs=72):
    return f'<div id="{i}" class="blk os" style="left:80px;top:{top}px;width:{w}px;height:120px;background:{col};color:#fff;font-size:{fs}px;justify-content:flex-start;padding-left:30px;box-sizing:border-box;transform-origin:0 50%">{txt}</div>'

KEY = '<svg id="{i}" width="240" height="112" viewBox="0 0 300 140" style="position:absolute;left:{x}px;top:{y}px;filter:drop-shadow(0 0 16px rgba(255,194,58,.8))"><circle cx="60" cy="70" r="44" fill="none" stroke="#ffc23a" stroke-width="20"/><rect x="100" y="60" width="185" height="20" rx="10" fill="#ffc23a"/><rect x="245" y="60" width="18" height="48" rx="4" fill="#ffc23a"/><rect x="210" y="60" width="18" height="36" rx="4" fill="#ffc23a"/></svg>'

def aluguel(D):
    P = []
    h = bar("a1", 300, 620, "#e5484d", "ALUGUEL", 96) + '<div class="os" id="a2" style="position:absolute;left:720px;top:300px;font-size:120px;color:#fff">+</div>' + bar("a3", 440, 700, "#e5484d", "PARCELA?", 96) + tag("a4", 80, 600, "ninguém aguenta")
    P.append(grp("a", 0, 7.7, h + strap("a5", "Faz essa conta comigo"), 'tl.from("#a1",{scaleX:0,duration:0.4,ease:"power3.out"},0.4); tl.from("#a2",{scale:0,duration:0.25,ease:"back.out(3)"},0.9); tl.from("#a3",{scaleX:0,duration:0.4,ease:"power3.out"},1.0); pop("#a4",3.4); tl.set("#a5",{opacity:0},0); tl.to("#a5",{opacity:1,duration:0.01},5.5);' + WIPE("#a5", 5.5)))
    P.append(grp("b", 7.7, 11.3, strap("b0", "Hoje") + bar("b1", 330, 920, "#e5484d", "ALUGUEL · TODO MÊS", 64), WIPE("#b0", 7.8) + 'tl.from("#b1",{scaleX:0,duration:0.6,ease:"power2.out"},9.4);'))
    bl = "".join(f'<div id="cb{k}" style="position:absolute;left:{80+k*150}px;top:440px;width:130px;height:110px;border-radius:16px;background:#3ec3f0"></div>' for k in range(6))
    P.append(grp("c", 11.3, 17.8, strap("c0", "Comprando na planta") + '<div class="bc" id="c1" style="position:absolute;left:80px;top:340px;font-size:56px;color:#fff">ENTRADA PARCELADA NA OBRA</div>' + bl + tag("c2", 80, 600, "valores pequenos"), WIPE("#c0", 11.4) + WIPE("#c1", 13.2) + "".join(f'tl.from("#cb{k}",{{scale:0,duration:0.25,ease:"back.out(3)"}},{13.8+k*0.3});' for k in range(6)) + 'pop("#c2",15.7);'))
    h = strap("d0", "Pegou a chave") + KEY.format(i="dk", x=780, y=225) + '<div class="os" id="d1" style="position:absolute;left:80px;top:330px;font-size:120px;color:#e5484d;text-decoration:line-through">ALUGUEL</div>' + bar("d2", 480, 800, "#33d17a", "FINANCIAMENTO", 84)
    P.append(grp("d", 17.8, 24.7, h, WIPE("#d0", 17.9) + 'tl.from("#dk",{y:-80,opacity:0,duration:0.5,ease:"back.out(2)"},20.0); tl.to("#dk",{y:-12,duration:1.2,yoyo:true,repeat:3,ease:"sine.inOut"},20.5); tl.from("#d1",{x:-600,opacity:0,duration:0.35},20.6); tl.from("#d2",{scaleX:0,duration:0.5,ease:"power3.out"},22.1);'))
    sh, sj = stamp("e1", "TROCA,", "NÃO SOMA", 24.85, 700, 150, 80)
    P.append(grp("e", 24.7, 27.3, sh, sj))
    P.append(grp("f", 27.3, 35.3, strap("f0", "O que você ganha") + tag("f1", 80, 330, "cozinha") + tag("f2", 80, 430, "varanda pro verde") + tag("f3", 80, 530, "quarto com beliche"), WIPE("#f0", 27.4) + 'pop("#f1",29.8); pop("#f2",30.7); pop("#f3",32.8);'))
    P.append(grp("g", 35.3, 39.3, strap("g0", "No condomínio") + tag("g1", 80, 330, "piscina") + tag("g2", 80, 430, "academia") + tag("g3", 80, 530, "pet place"), WIPE("#g0", 35.35) + 'pop("#g1",35.4); pop("#g2",36.4); pop("#g3",37.0);'))
    mh, mj = metro("hm", [("USP", "5 MIN", 40.6), ("UNIP", "3 MIN", 42.0)], 39.4, "Tudo perto")
    P.append(grp("h", 39.3, 43.4, mh, mj))
    sh, sj = stamp("i1", "CURY", "uma das mais premiadas do país", 43.8, 760, 190)
    P.append(grp("i", 43.4, 47.9, sh, sj))
    ch, cj = cta("k", 0, None, 48.0, "que eu faço a sua conta de graça", D)
    P.append(grp("k", 47.9, D + 0.2, ch, cj))
    build("ia-aluguel", D, P)

def surpresas(D):
    P = []
    h = '<div class="blk os" id="a1" style="left:80px;top:310px;width:900px;height:220px;background:#1d6fd6;color:#fff;font-size:150px;white-space:nowrap">3 SURPRESAS</div>' + strap("a0", "A 5 min da USP") + tag("a2", 80, 560, "ninguém espera")
    P.append(grp("a", 0, 4.7, h, WIPE("#a0", 0.3) + WIPE("#a1", 1.0) + 'pop("#a2",3.0);'))
    P.append(grp("b", 4.7, 9.0, strap("b0", "As 3 que mais me surpreenderam") + "".join(f'<div class="os" id="b{k}" style="position:absolute;left:{120+(k-1)*300}px;top:340px;width:220px;height:220px;border-radius:50%;background:rgba(13,23,36,.92);border:10px solid #ffc23a;color:#ffc23a;font-size:150px;display:flex;align-items:center;justify-content:center;box-sizing:border-box">{4-k}</div>' for k in (1, 2, 3)), WIPE("#b0", 5.0) + 'tl.from(["#b1","#b2","#b3"],{scale:0,duration:0.3,stagger:0.25,ease:"back.out(3)"},5.8);'))
    rh, rj = rank("c", 3, "COZINHA", 9.1)
    P.append(grp("c", 9.0, 17.1, rh + tag("c1", 80, 490, "corredor iluminado") + tag("c2", 80, 590, "tudo à mão"), rj + 'pop("#c1",11.8); pop("#c2",13.3);'))
    rh, rj = rank("d", 2, "QUARTO KIDS", 17.2)
    P.append(grp("d", 17.1, 27.3, rh + tag("d1", 80, 490, "com beliche") + tag("d2", 80, 590, "cabe a família inteira") + tag("d3", 80, 690, "casal com espaço", 50, "#1d6fd6"), rj + 'pop("#d1",20.0); pop("#d2",21.7); pop("#d3",24.1);'))
    rh, rj = rank("e", 1, "O SEGREDO", 27.4)
    sh, sj = stamp("e5", "VARANDA", "de frente pro verde", 29.35, 760, 170)
    P.append(grp("e", 27.3, 36.4, rh + sh + tag("e6", 80, 690, "café aqui todo dia"), rj + 'tl.to("#er",{opacity:0,duration:0.2},29.15);' + sj + 'pop("#e6",33.3);'))
    P.append(grp("f", 36.4, 43.0, strap("f0", "No condomínio") + tag("f1", 80, 330, "piscina adulto e infantil") + tag("f2", 80, 430, "academia") + tag("f3", 80, 530, "pet place") + tag("f4", 80, 630, "brinquedoteca"), WIPE("#f0", 36.5) + 'pop("#f1",37.7); pop("#f2",39.5); pop("#f3",40.5); pop("#f4",41.4);'))
    mh, mj = metro("gm", [("UNIP", "3 MIN", 43.3), ("USP", "5 MIN", 44.9), ("VILLA-LOBOS", "9 MIN", 46.2)], 43.0, "Tudo perto")
    P.append(grp("g", 43.0, 48.3, mh, mj))
    ch, cj = cta("k", 0, None, 48.4, "que eu te mando o tour completo", D)
    P.append(grp("k", 48.3, D + 0.2, ch, cj))
    build("ia-surpresas", D, P)

D = float(sys.argv[2])
{"aluguel": aluguel, "surpresas": surpresas}[sys.argv[1]](D)
