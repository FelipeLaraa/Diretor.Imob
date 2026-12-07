import glob
d = glob.glob("/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd")[0]
c = open(d + "/r3v2_cut_v7.bak", encoding="utf-8").read()
def rep(a, b):
    global c
    assert a in c, a
    c = c.replace(a, b)
rep("crop=950:1920:0:0,pad=1080:1920:130:0,fillborders=left=130:mode=smear,", "scale=886:1574:flags=lanczos,pad=1080:1920:164:120:color=0x0C2237,")
rep("def zm(sec):", "def zm(sec, amt=0.06):")
rep("(1+0.06*t/{sec})/2)*2':h='trunc(1920*(1+0.06*t/{sec})/2)*2'", "(1+{amt}*t/{sec})/2)*2':h='trunc(1920*(1+{amt}*t/{sec})/2)*2'")
rep("{zm(NS1/FPS)}", "{zm(NS1/FPS, 0.03)}")
open(d + "/r3v2_cut.py", "w", encoding="utf-8").write(c)
