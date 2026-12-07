import glob, re
d = glob.glob("/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd")[0]
s = open(d + "/r3v2_scene_v4.bak", encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)
rep("D = 14.87; VID", "D = 18.13; VID")
# CSS faixa navy atras da legenda / rodape dos slides
rep('</style>"""', '.band{position:absolute;left:0;top:1300px;width:1080px;height:620px;opacity:0;background:linear-gradient(180deg,rgba(13,34,56,0) 0%,rgba(13,34,56,.9) 9%,rgba(13,34,56,.96) 20%,#0D2238 36%)}\n</style>"""')
rep("""tl.set("#dimD",{opacity:0},12.45);tl.set("#dimF",{opacity:1},12.45);')""",
    """tl.set("#dimD",{opacity:0},9.633);tl.set("#dimF",{opacity:1},16.7);')\nadd('<div class="band" id="band"></div>', 'tl.fromTo("#band",{opacity:0},{opacity:1,duration:0.2},9.633); tl.to("#band",{opacity:0,duration:0.15},16.55);')""")
# pino y>=200
rep('left:375px;top:120px;width:330px', 'left:375px;top:210px;width:330px')
rep('{x:-335,y:-60,scale:0.65', '{x:-335,y:0,scale:0.65')
# gancho
rep('id="h1" style="top:236px;font-size:108px', 'id="h1" style="top:316px;font-size:92px')
rep('<div class="ctr" style="top:366px"><div id="h2"', '<div class="ctr" style="top:418px"><div id="h2"')
rep('padding:12px 48px 18px;font-size:104px', 'padding:10px 44px 16px;font-size:90px')
rep('<div class="ctr" style="top:300px"><div id="e1"', '<div class="ctr" style="top:330px"><div id="e1"')
rep('padding:14px 50px 20px;font-size:100px', 'padding:12px 46px 18px;font-size:90px')
# entra comigo
rep('<div class="ctr" style="top:230px"><div id="s1"', '<div class="ctr" style="top:310px"><div id="s1"')
# mapa
rep('left:60px;top:140px;width:960px;height:300px', 'left:60px;top:270px;width:960px;height:300px')
# rotulos
rep('style="top:480px"><div class="t"', 'style="top:610px"><div class="t"')
rep('room("rm2", 8.68, 10.82,', 'room("rm2", 8.68, 9.6,')
s = re.sub(r'room\("rm3".*\n', '', s)
a = s.index("# ---------- chip NORTE / SUL"); b = s.index("# ---------- CTA")
s = s[:a] + s[b:]
# CTA
rep('grp("g5", 12.45, D + 0.5,', 'grp("g5", 16.7, D + 0.5,')
rep('ease:"back.out(2)"},12.5);', 'ease:"back.out(2)"},16.75);')
rep('duration:0.35,ease:"power3.out"},12.88);', 'duration:0.35,ease:"power3.out"},17.14);')
rep('>comigo</div>\',', '''>comigo</div>'
    '<div class="ctr" style="top:482px"><div id="c4" class="bc" style="display:inline-block;background:#0D2238;color:#fff;border-radius:14px;padding:12px 34px 14px;font-size:46px;letter-spacing:.18em;box-shadow:0 10px 26px rgba(0,0,0,.45)">no <span style="color:#F2B33D">direct</span></div></div>',''')
rep('ease:"sine.inOut"},13.2);\')', '''ease:"sine.inOut"},17.5);'
    'tl.fromTo("#c4",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.35,ease:"back.out(2.4)"},17.55);')''')
# legenda
rep('HLS = {"investimento", "rentabilidade", "villa-lobos", "norte", "sul", "comigo"}', 'HLS = {"investimento", "rentabilidade", "villa-lobos", "norte", "sul", "comigo", "800"}')
rep("quanto sentido sul|vem falar comigo", "quanto sentido sul|são apartamentos|que eu consigo|formalizar uma|proposta com|r$ 800|de entrada|vem falar comigo")
# sfx
rep('W, P, TK, DG = "fast-whoosh", "pop", "tick", "notification-ding"', 'W, P, TK, DG, C_ = "fast-whoosh", "pop", "tick", "notification-ding", "coin"')
i = s.index("snd = ["); j = s.index("json.dump([dict(file", i)
s = s[:i] + """snd = [(W, 0.02, -22), (P, 0.3, -26), (W, 3.34, -24), (P, 3.4, -24), (W, 4.75, -22), (W, 5.42, -26), (P, 5.73, -22), (P, 6.75, -22), (P, 7.71, -22),
       (TK, 6.8, -26), (TK, 8.7, -26), (W, 9.63, -24), (W, 12.47, -24), (C_, 15.48, -20), (W, 16.72, -22), (DG, 17.2, -20), (TK, 17.55, -26)]
""" + s[j:]
open(d + "/r3v2_scene.py", "w", encoding="utf-8").write(s)
print("ok")
