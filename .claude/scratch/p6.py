p='/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch/fr2.py'; h=open(p,encoding='utf-8').read().replace('\r','')
R=[('FIXW = {"Tuzinho,"','FIXW = {"a Tuzinho,": "o ato,", "a Tuzinho": "o ato", "A Tuzinho": "o ato", "Tuzinho,"'),
('''            if txt.startswith("@"):
                p["ly"] = y + 70; continue''','''            if txt.startswith("@") and "·" in txt:
                for side, part in zip(("left:40px", "right:40px"), [s.strip() for s in txt[1:].split("·")]):
                    sid = f"p{i}s{side[0]}"
                    html += f'<div class="lbl" id="{sid}" style="{side};top:1010px;font-size:54px;letter-spacing:5px;background:#F2B33D;color:#0D2238;padding:10px 22px;opacity:0">{part}</div>'
                    js += f'tl.fromTo("#{sid}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.7)"}},{t + 0.6 + (0.15 if side[0] == "r" else 0)});'
                    ids.append("#" + sid)
                continue
            if txt.startswith("@"):
                p["ly"] = y + 70; continue'''),
('--quality standard','--quality delivery'),
('overlay=0:0:shortest=1,ass=','overlay=0:0:shortest=1{PH},ass='),
('-c:v libx264 -crf 28 -preset medium','-c:v libx264 -crf 17 -preset slow'),
('''    fontdir = P + "/assets/fonts"''','''    fontdir = P + "/assets/fonts"
    PH = ""
    if c.get("photo"):
        (x, yy), (a0, a1) = c["ph_xy"], c["ph_t"]
        PH = f"[ov];movie={c['photo']}[ph];[ov][ph]overlay=x={x}:y={yy}:enable='between(t,{a0},{a1})'"'''),
('out="Floyd-R2-Tour.mp4",','out="Floyd-R2-Tour.mp4", photo="/tmp/cli_card.png", ph_xy=(560, 470), ph_t=(0.55, 2.6),'),
]
for a,b in R:
    assert a in h, a[:60]; h=h.replace(a,b)
open(p,'w',encoding='utf-8').write(h); print('patched')
