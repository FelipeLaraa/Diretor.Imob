import numpy as np, subprocess, json, os
SR=44100; FPS=30
J=os.path.expanduser("~/Downloads/editonny/2026-12-07-matheus-bala-perdizes"); os.chdir(J+"/work")
SFXD=os.path.expanduser("~/Downloads/editonny/2026-11-16-matheus-corretor/assets/sfx/")
def load(p,af=None):
    c=["ffmpeg","-v","error","-i",p]+(["-af",af] if af else [])+["-f","f32le","-ac","1","-ar",str(SR),"-"]
    return np.frombuffer(subprocess.check_output(c,stdin=subprocess.DEVNULL),dtype=np.float32).astype(np.float64)
def lufs(x):
    x.astype(np.float32).tofile("l.f32")
    r=subprocess.run(["ffmpeg","-hide_banner","-f","f32le","-ar",str(SR),"-ac","1","-i","l.f32","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True,stdin=subprocess.DEVNULL)
    return float([l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
TG=12.5; GAP=0.22
segs=[(5.0,7.95),(10.4,11.55),(12.4,13.0),(15.85,16.8),(18.2,19.9),(22.9,23.85),(26.6,28.0),(32.3,34.3)]
fr=[round((b-a)*FPS) for a,b in segs]
tl0=[];t=TG
for f in fr: tl0.append(t); t+=f/FPS
CTA0=round(t*FPS)/FPS; HOLD=3.8; TOT=round((CTA0+HOLD)*FPS)/FPS
def tl(src):
    for (a,b),s0,f in zip(segs,tl0,fr):
        if a-1e-6<=src<=a+f/FPS+0.02: return s0+(src-a)
    raise Exception(src)
IAw=[load(f"tts/{n:02d}.wav") for n in range(1,8)]
starts=[0.0]
for n in range(5): starts.append(starts[-1]+len(IAw[n])/SR+GAP)
print("IA starts",[round(s,2) for s in starts],"decorado at",round(starts[5]+1.0,2),"IA end",round(starts[5]+len(IAw[5])/SR,2))
N=int(TOT*SR)
def put(buf,x,t):
    i=int(t*SR); n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]
ia=np.zeros(N)
for w,s in zip(IAw[:6],starts): put(ia,w,s)
cs=CTA0+0.35; put(ia,IAw[6],cs)
ia*=10**((-14-lufs(ia))/20)
# Matheus
m=load("../in/perdizes.mp4","highpass=f=90,afftdn=nr=8:nf=-45,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=-20dB:ratio=3.5:attack=8:release=120:makeup=3")
mt=np.zeros(N); F=int(0.025*SR)
def seg_audio(a,b):
    x=m[int(a*SR):int(b*SR)].copy(); x[:F]*=np.linspace(0,1,F); x[-F:]*=np.linspace(1,0,F); return x
for i,((a,b),s0,f) in enumerate(zip(segs,tl0,fr)):
    if i==0:  # IA still talking until ~14.05: Matheus enters at src 6.47
        a2=6.47; put(mt,seg_audio(a2,a+f/FPS),s0+(a2-a))
    else: put(mt,seg_audio(a,a+f/FPS),s0)
mt*=10**((-14-lufs(mt[int(13.9*SR):int(CTA0*SR)]))/20)
# SFX
def sf(n):
    x=load(SFXD+n+".wav"); return x/(np.max(np.abs(x))+1e-9)
tt=np.arange(int(0.8*SR))/SR
rng=np.random.default_rng(3)
scr=rng.standard_normal(len(tt))*(0.6+0.4*np.sin(2*np.pi*48*tt))*np.exp(-tt*3.2)
scr+=0.5*np.sin(2*np.pi*3100*tt)*np.exp(-tt*6)+0.3*np.sin(2*np.pi*4700*tt)*np.exp(-tt*8)
scr=np.convolve(scr,[1,-0.9]) [:len(tt)]; scr/=np.max(np.abs(scr))
vpk=max(np.max(np.abs(ia)),np.max(np.abs(mt)))
labels=json.load(open("/dev/stdin")) if False else None
LAB=[("COZINHA",6.40,8.0),("VARANDA GOURMET",7.14,8.9),("SALA DE ESTAR",14.2,16.8),("BANHEIRO",19.2,19.9),("QUARTO",23.2,24.6),("SUÍTE",27.4,28.3)]
# labels que mudam num mesmo corte: COZINHA fica ate varanda entrar
LAB=[("COZINHA",6.40,7.10),("VARANDA GOURMET",7.14,7.95),("SALA DE ESTAR",15.9,16.8),("BANHEIRO",19.2,19.9),("QUARTO",23.2,23.85),("SUÍTE",27.4,28.0)]
labtl=[(n,tl(a),tl(b)) for n,a,b in LAB]
EV=[("fast-whoosh",2.08,-13),("fast-whoosh",3.5,-13),("fast-whoosh",6.0,-13),("dull-thud",6.06,-9),("fast-whoosh",6.86,-14),("SCR",9.1,-12),("fast-whoosh",TG-0.08,-6),("pop",CTA0+0.05,-10)]
EV+=[("tick",a,-16) for n,a,b in labtl]
s=np.zeros(N)
for n,t0,db in EV:
    x=scr if n=="SCR" else sf(n)
    put(s,x*vpk*10**(db/20),t0)
w0=tl0[7]-0.15; w1=CTA0+0.1
s[int(w0*SR):int(w1*SR)]*=10**(-3/20)
mix=ia+mt+s
g=-14-lufs(mix); print("mix I",g)
mix.astype(np.float32).tofile("mix_raw2.f32")
subprocess.check_call(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","mix_raw2.f32","-af",f"volume={g}dB,alimiter=limit=0.84:level=disabled:attack=3:release=60","-ar","48000","mix_v2.wav"],stdin=subprocess.DEVNULL)
json.dump({"segs":segs,"fr":fr,"tl0":tl0,"TG":TG,"CTA0":CTA0,"TOT":TOT,"lab":labtl,"cs":cs,"starts":starts},open("plan_v2.json","w"))
print("plan: tour end",CTA0,"total",TOT,"labels",labtl)
