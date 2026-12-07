import glob
d = glob.glob("/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd")[0]
s = open(d + "/r3v2_scene_v6.bak", encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)
rep("""        else: parts.append(x["t"])""", """        else: parts.append(x["t"])
        if x["t"] in ("tanto", "quanto"): parts.append("no")""")
rep("""lh += f'<div class="L" id="L{i}"><div class="lg">{" ".join(parts)}</div></div>'""",
    """fs = ' style="font-size:82px"' if len(re.sub("<[^>]+>", "", " ".join(parts))) > 19 else ""
    lh += f'<div class="L" id="L{i}"><div class="lg"{fs}>{" ".join(parts)}</div></div>'""")
rep('tl.to("#band",{opacity:0,duration:0.15},16.55);', 'tl.set("#band",{opacity:0},16.7);')
open(d + "/r3v2_scene.py", "w", encoding="utf-8").write(s)

c = open(d + "/r3v2_cut_v6.bak", encoding="utf-8").read()
HS = ",huesaturation=colors=b+c:saturation=-1:strength=10"
for k in ['trim=9.0:9.8,setpts=PTS-STARTPTS,setsar=1', 'trim=0.0:2.0,setpts=PTS-STARTPTS,setsar=1', 'trim=15.2:17.1,setpts=PTS-STARTPTS,setsar=1', 'trim=11.0:13.2,setpts=PTS-STARTPTS,setsar=1']:
    assert k in c, k
    c = c.replace(k, k + HS)
a = '[3:v]fps=30,setpts=PTS-STARTPTS,trim=end_frame={NS1+XF}'
assert a in c
c = c.replace(a, '[3:v]crop=950:1920:0:0,pad=1080:1920:130:0,fillborders=left=130:mode=mirror,fps=30,setpts=PTS-STARTPTS,trim=end_frame={NS1+XF}')
old = 'f.append(f"[x2][C]xfade=transition=fade:duration={T:.4f}:offset={B3/FPS:.4f}[bg]")'
assert old in c
c = c.replace(old, 'f.append(f"[x2]trim=end_frame={B3},setpts=PTS-STARTPTS[x2t]")\nf.append("[x2t][C]concat=n=2:v=1:a=0[bg]")')
open(d + "/r3v2_cut.py", "w", encoding="utf-8").write(c)
print("ok")
