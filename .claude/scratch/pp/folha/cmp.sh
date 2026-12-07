cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/pp/folha
for f in g07 g05; do ffmpeg -y -v error -i $f.jpg -vf scale=900:-1 -q:v 4 /tmp/s_$f.jpg; done
python3 - <<'P'
import base64
b={f:base64.b64encode(open(f'/tmp/s_{f}.jpg','rb').read()).decode() for f in ['g07','g05']}
def ph(font,bg,title,word,sub,cap):
    return f'''<div class="ph"><div class="scr"><div class="c"><div class="bg" style="background-image:url(data:image/jpeg;base64,{b[bg]})"></div><div class="dim"></div>
<div style="position:absolute;left:0;top:250px;width:1080px;text-align:center;font-family:'Barlow Condensed';font-weight:700;letter-spacing:.32em;text-transform:uppercase;font-size:40px;color:#f3eee2">{sub}</div>
<div class="{font}" style="position:absolute;left:0;top:320px;width:1080px;text-align:center;line-height:.95;color:#f3eee2;text-shadow:0 8px 30px rgba(0,0,0,.5)">{word}</div>
<div style="position:absolute;left:0;top:1380px;width:1080px;text-align:center" class="cap {font}c">{cap}</div></div></div><div class="cap2">{title}</div></div>'''
h=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fraunces x Oi</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT,WONK@9..144,800,100,1&family=Oi&family=Barlow+Condensed:wght@700&display=swap" rel="stylesheet">
<style>body{{margin:0;background:#efe9dc;color:#1f2a1c;font-family:'Barlow Condensed'}}.w{{max-width:1100px;margin:0 auto;padding:28px 16px}}
h1{{font-family:Fraunces;font-size:40px;margin:0 0 6px}}.row{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px;justify-items:center;margin-top:18px}}
.ph{{width:324px}}.cap2{{text-align:center;font-size:20px;margin-top:8px}}.scr{{width:324px;height:576px;border-radius:22px;overflow:hidden;position:relative;box-shadow:0 8px 30px rgba(0,0,0,.25)}}
.c{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform:scale(.3);transform-origin:0 0}}.bg{{position:absolute;inset:0;background-size:cover;background-position:center}}
.dim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,22,12,.6),rgba(15,22,12,.1) 45%,rgba(15,22,12,.65))}}
.fr{{font-family:Fraunces;font-variation-settings:"SOFT" 100,"WONK" 1;font-weight:800;font-size:170px}}.oi{{font-family:Oi;font-size:120px}}
.cap{{color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.65)}}.frc{{font-size:104px}}.oic{{font-size:72px}}
.lst{{font-size:44px;line-height:1.25;margin-top:6px}}</style></head><body><div class="w"><h1>Fraunces × Oi, na mesma tela</h1>
<div class="row">{ph("fr","g07","Fraunces · gancho","Barra<br>Funda","3 a 6 salários","sair do aluguel?")}{ph("oi","g07","Oi · gancho","Barra<br>Funda","3 a 6 salários","sair do aluguel?")}</div>
<div class="row">{ph("fr","g05","Fraunces · CTA","Perdizes","comenta","comenta perdizes")}{ph("oi","g05","Oi · CTA","Perdizes","comenta","comenta perdizes")}</div>
<div class="row"><div><div class="fr lst" style="font-size:44px">piscina · beach tennis · academia · churrasqueira</div><div class="cap2">Fraunces · texto corrido</div></div><div><div class="oi lst" style="font-size:36px">piscina · beach tennis · academia · churrasqueira</div><div class="cap2">Oi · texto corrido</div></div></div>
</div></body></html>'''
open('fraunces-x-oi.html','w',encoding='utf-8').write(h)
P
