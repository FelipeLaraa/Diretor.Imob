cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/pp/folha
for f in g07 g09 g05; do ffmpeg -y -v error -i $f.jpg -vf scale=900:-1 -q:v 4 /tmp/s_$f.jpg; done
python3 - <<'P'
import base64
h=open('folha-estilo.html',encoding='utf-8').read()
for f in ['g07','g09','g05']:
    b=base64.b64encode(open(f'/tmp/s_{f}.jpg','rb').read()).decode()
    h=h.replace(f'url({f}.jpg)',f'url(data:image/jpeg;base64,{b})')
open('folha-perdizes.html','w',encoding='utf-8').write(h); print(len(h))
P
ls ~/.cache/ms-playwright 2>/dev/null; which chromium google-chrome chromium-browser 2>/dev/null; ls ~/.cache/puppeteer 2>/dev/null
