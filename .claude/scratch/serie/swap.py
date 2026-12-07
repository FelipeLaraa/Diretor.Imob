h = open('gen.py', encoding='utf-8').read().replace('\r', '')
a = h.index('def v4():'); b = h.index('\n', h.index('return D', a)) + 1
h = h[:a] + open('v4b.py', encoding='utf-8').read().replace('\r', '') + h[b:]
h = h.replace('for vid, fn in [("se1", v1), ("se2", v2), ("se3", v3), ("se4", v4)]:', 'for vid, fn in [("se4", v4)]:')
open('gen4.py', 'w', encoding='utf-8').write(h); print('ok')
