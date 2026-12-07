import cv2, numpy as np, os, sys
OUT=os.path.expanduser('~/Downloads/editonny/2026-11-10-erros-esfera'); os.makedirs(OUT,exist_ok=True)
logo=cv2.imread(os.path.expanduser('~/Downloads/editonny/marcas/atmosfera-jaguare/logo_p1_300dpi.png'))
b,g,r=[logo[:,:,i].astype(int) for i in range(3)]
ys,xs=np.where((b>90)&(b-r>40))
cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2; R0=((xs.max()-xs.min())+(ys.max()-ys.min()))/4
print('sphere',cx,cy,R0,logo.shape)
W,H,FPS=1080,1920,24
def sphere_layer(R,ccx,ccy,alpha=1.0,bg=0.0,w=W,h=H):
    s=R/R0
    M=np.float32([[s,0,ccx-cx*s],[0,s,ccy-cy*s]])
    img=cv2.warpAffine(logo,M,(w,h),flags=cv2.INTER_LINEAR,borderValue=tuple(int(v) for v in logo[5,5]))
    yy,xx=np.mgrid[0:h,0:w]
    d=np.sqrt((xx-ccx)**2+(yy-ccy)**2)
    m=np.clip((R-d)/2.5,0,1)  # soft edge
    a=np.maximum(m,bg)*alpha
    return np.dstack([img,(a*255).astype(np.uint8)])
ease=lambda k:1-(1-k)**3
def seq(name,n,f):
    d=f'{OUT}/{name}';os.makedirs(d,exist_ok=True)
    for i in range(n): cv2.imwrite(f'{d}/{i:04d}.png',f(i/FPS))
# intro: 7.45 -> 8.55 (1.1s)
def intro(t):
    if t<0.35: R=520*ease(t/0.35); al=1
    elif t<0.55: R=520+(1300-520)*ease((t-0.35)/0.2); al=1
    elif t<0.7: R=1300; al=1
    else: R=1300+300*(t-0.7); al=max(0,1-(t-0.7)/0.4)
    return sphere_layer(max(R,1),540,900,al)
pass #seq('intro',int(1.1*FPS),intro)
# mini marker on transit map: 33.6 -> 41.3, 160x160 tile centered on dot (120,470)
def mini(t):
    k=min(1,t/0.4); R=54*ease(k)
    lay=sphere_layer(max(R,1),80,80,1,0,160,160)
    p=(t%1.4)/1.4; rr=int(46+30*p); a=int(255*(1-p))
    ring=np.zeros((160,160,4),np.uint8); cv2.circle(ring,(80,80),rr,(23,162,246,a),3,cv2.LINE_AA)
    cv2.circle(ring,(80,80),int(R)+2,(23,162,246,255),5,cv2.LINE_AA)
    out=lay.copy(); m=ring[:,:,3:]/255.0
    out[:,:,:3]=(out[:,:,:3]*(1-m)+ring[:,:,:3]*m).astype(np.uint8); out[:,:,3]=np.maximum(out[:,:,3],ring[:,:,3])
    return out
seq('mini2',int(7.7*FPS),mini)
# outro: 58.3 -> end (~0.97s): sphere closes onto logo, navy fills outside
def outro(t):
    k=min(1,t/0.45); R=1300-(1300-470)*ease(k)
    return sphere_layer(R,540,900,1,bg=min(1,t/0.45))
pass #seq('outro',24,outro)
print('ok')
