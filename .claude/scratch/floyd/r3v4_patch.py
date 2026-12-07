import glob
d = glob.glob("/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd")[0]
s = open(d + "/r3v2_scene_v3.bak", encoding="utf-8").read()
new = open(d + "/r3v4_local.txt", encoding="utf-8").read()
a = s.index("# ---------- LOCAL"); b = s.index("# ---------- CTA")
s = s[:a] + new + s[b:]
s = s.replace(".lbl{position:absolute;text-align:left;color:#fff;font-size:42px;", ".lbl{position:absolute;text-align:left;color:#fff;font-size:36px;")
css = """.dimD{position:absolute;inset:0;opacity:0;background:linear-gradient(180deg,rgba(8,20,34,.42),rgba(8,20,34,0) 22%,rgba(8,20,34,0) 70%,rgba(8,20,34,.55) 88%,rgba(8,20,34,.7) 100%)}
.lab{position:absolute;left:40px;display:inline-block}
.lab .t{background:#0D2238;color:#fff;font-family:BarlowF;font-weight:700;text-transform:uppercase;font-size:64px;letter-spacing:.14em;line-height:1;padding:16px 36px 16px 40px;border-radius:16px;box-shadow:0 10px 26px rgba(0,0,0,.45);white-space:nowrap}
.lab .t b{color:#F2B33D;font-weight:700;display:inline-block}
.lab .u{height:12px;border-radius:6px;background:#F2B33D;margin-top:12px;transform-origin:0 50%;box-shadow:0 4px 10px rgba(0,0,0,.35)}
</style>\"\"\""""
assert '</style>"""' in s
s = s.replace('</style>"""', css, 1)
old = """add('<div class="dim"></div>')"""
assert old in s
s = s.replace(old, """add('<div class="dim" id="dimF"></div><div class="dimD" id="dimD"></div>', 'tl.set("#dimF",{opacity:0},4.75);tl.set("#dimD",{opacity:1},4.75);tl.set("#dimD",{opacity:0},12.45);tl.set("#dimF",{opacity:1},12.45);')""")
i = s.index("snd = ["); j = s.index("json.dump([dict(file", i)
s = s[:i] + """snd = [(W, 0.02, -22), (P, 0.3, -26), (W, 3.34, -24), (P, 3.4, -24), (W, 4.75, -22), (W, 5.42, -26), (P, 5.73, -22), (P, 6.75, -22), (P, 7.71, -22),
       (TK, 6.8, -26), (TK, 8.7, -26), (TK, 10.9, -26), (W, 10.66, -24), (W, 12.04, -24), (W, 12.5, -22), (DG, 12.92, -20)]
""" + s[j:]
open(d + "/r3v2_scene.py", "w", encoding="utf-8").write(s)
print("patched")
