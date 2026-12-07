import base64,os
os.chdir("/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos")
p='.claude/scratch/bolha-formatos.html';h=open(p,encoding='utf-8').read()
b=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open('mockup-juros-v2-frames/'+f,'rb').read()).decode()
h=h.replace('__F38__',b('f38.jpg')).replace('__F4__',b('f4.jpg'))
open(p,'w',encoding='utf-8').write(h)
