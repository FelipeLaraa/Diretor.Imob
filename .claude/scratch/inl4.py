import base64,os
os.chdir("/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos")
h=open('.claude/scratch/molduras.tpl.html',encoding='utf-8').read()
b=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open('mockup-juros-v2-frames/'+f,'rb').read()).decode()
open('molduras-celular.html','w',encoding='utf-8').write(h.replace('__BG__',b('deco8.jpg')).replace('__FACE__',b('rosto.jpg')))
