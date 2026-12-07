import glob
d = glob.glob("/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd")[0]
s = open(d + "/r3v2_scene_v4.bak", encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) >= 1, a
    s = s.replace(a, b)
rep("D = 14.87; VID", "D = 18.87; VID")
rep('tl.set("#dimD",{opacity:0},12.45);tl.set("#dimF",{opacity:1},12.45);', 'tl.set("#dimD",{opacity:0},12.45);tl.set("#dimF",{opacity:1},16.45);')
# pino some nos slides
rep("""ease:"power3.inOut"},4.75);')""", """ease:"power3.inOut"},4.75);'
    'tl.to("#pino",{opacity:0,duration:0.1},12.4); tl.to("#pino",{opacity:1,duration:0.2},16.4);')""")
# CTA +4.0
rep('grp("g5", 12.45, D + 0.5,', 'grp("g5", 16.45, D + 0.5,')
rep('ease:"back.out(2)"},12.5);', 'ease:"back.out(2)"},16.5);')
rep('duration:0.35,ease:"power3.out"},12.88);', 'duration:0.35,ease:"power3.out"},16.88);')
rep('ease:"sine.inOut"},13.2);', 'ease:"sine.inOut"},17.2);')
# legenda: fala do CTA +4.0; legenda some nos slides
rep('toks = [dict(t=norm(w["text"]), s=w["start"], e=w["end"]) for w in words]',
    'SH = lambda x: x + (4.0 if x >= 12.45 else 0)\ntoks = [dict(t=norm(w["text"]), s=SH(w["start"]), e=SH(w["end"])) for w in words]')
rep("    hit = False; parts = []", "    if sh < 12.45 and en > 12.45: en = 12.45\n    hit = False; parts = []")
rep("(W, 12.04, -24), (W, 12.5, -22), (DG, 12.92, -20)]", "(W, 12.04, -24), (W, 12.47, -24), (W, 14.47, -24), (C_, 14.75, -20), (W, 16.5, -22), (DG, 16.92, -20)]")
rep('W, P, TK, DG = "fast-whoosh", "pop", "tick", "notification-ding"', 'W, P, TK, DG, C_ = "fast-whoosh", "pop", "tick", "notification-ding", "coin"')
open(d + "/r3v2_scene.py", "w", encoding="utf-8").write(s)
print("ok")
