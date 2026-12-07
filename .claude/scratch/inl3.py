import base64,os,re
os.chdir("/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos")
p='.claude/scratch/bolha-formatos.html';h=open(p,encoding='utf-8').read()
b=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open('mockup-juros-v2-frames/'+f,'rb').read()).decode()
h=re.sub(r"const BG='[^']*',FACE='[^']*';","const BG='"+b('deco8.jpg')+"',FACE='"+b('rosto.jpg')+"';",h)
# remove cover gradient, fix crops
h=h.replace('<div class="o" style="left:0;top:1380px;width:480px;height:540px;background:linear-gradient(90deg,#1b1a17,#1b1a1700)"></div>','')
h=h.replace("border:8px solid #fff;background-image:url(${FACE})\"","border:8px solid #fff;background-image:url(${FACE});background-size:594px 1056px;background-position:-81px -422px\"")
h=h.replace("background-size:760px 1351px;background-position:-200px -180px","background-size:810px 1440px;background-position:-177px -560px")
h=h.replace("background-size:900px 1600px;background-position:-250px -330px","background-size:756px 1344px;background-position:-140px -530px")
open(p,'w',encoding='utf-8').write(h)
