import base64,os
os.chdir("/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos")
p='mockup-juros-v2.html';h=open(p,encoding='utf-8').read()
d='mockup-juros-v2-frames'
m={f:'data:image/jpeg;base64,'+base64.b64encode(open(os.path.join(d,f),'rb').read()).decode() for f in os.listdir(d)}
import json
h=h.replace("const F='mockup-juros-v2-frames/';","const IMG="+json.dumps(m)+";")
h=h.replace('src="${F+fr.img}"','src="${IMG[fr.img]}"')
open(p,'w',encoding='utf-8').write(h)
