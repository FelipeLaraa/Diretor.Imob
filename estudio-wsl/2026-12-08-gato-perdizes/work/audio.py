import numpy as np, subprocess, json, os
SR=44100; FPS=30
J=os.path.expanduser("~/Downloads/editonny/2026-12-08-gato-perdizes"); os.chdir(J+"/work")
SFXD=os.path.expanduser("~/Downloads/editonny/2026-11-16-matheus-corretor/assets/sfx/")
def load(p,af=None):
    c=["ffmpeg","-v","error","-i",p]+(["-af",af] if af else [])+["-f","f32le","-ac","1","-ar",str(SR),"-"]
    return np.frombuffer(subprocess.check_output(c,stdin=subprocess.DEVNULL),dtype=np.float32).astype(np.float64)
def lufs(x):
    x.astype(np.float32).tofile("l.f32")
    r=subprocess.run(["ffmpeg","-hide_banner","-f","f32le","-ar",str(SR),"-ac","1","-i","l.f32","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True,stdin=subprocess.DEVNULL)
    return float([l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
TGAP=0.30; TAIL=1.0; HE=386/30; HGAP=0.10
MUS=os.path.expanduser('~/.local/share/editonny/visuals/library/music/calm/calm-windows-down.mp3')
W=[load(f"tts/{n:02d}.wav") for n in range(1,14)]
dur=lambda i: len(W[i])/SR
CUTS=[(143,165),(270,282),(336,348),(408,432)]
def mp(t):
    return t-sum(min(max(t*FPS-a,0),b-a) for a,b in CUTS)/FPS
plan=[mp(t) for t in [0.0,2.5,5.6,7.43,9.53,11.85]]
starts=[]
for i,p in enumerate(plan):
    s=p if i==0 else max(p,starts[-1]+dur(i-1)+HGAP)
    starts.append(s)
assert starts[5]+dur(5)<HE-0.3, starts
sofa0=HE+0.05
tstarts=[sofa0+dur(6)+TGAP]   # tour line 8 (sala)
for n in range(1,5): tstarts.append(tstarts[-1]+dur(7+n-1)+TGAP)
tend=tstarts[4]+dur(11)
CTA0=round(tend*FPS)/FPS; cs=CTA0+0.35
TOT=-(-(cs+dur(12)+TAIL)*FPS//1)/FPS
print("hook starts",[round(s,2) for s in starts],"ends",[round(s+dur(i),2) for i,s in enumerate(starts)])
print("sofa",sofa0,"tour starts",[round(s,2) for s in tstarts],"tend",round(tend,2),"CTA0",CTA0,"cs",round(cs,2),"TOT",TOT)
N=int(TOT*SR)
def put(buf,x,t):
    i=int(t*SR); n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]
ia=np.zeros(N)
for i,s in enumerate(starts): put(ia,W[i],s)
put(ia,W[6],sofa0)
for i,s in enumerate(tstarts): put(ia,W[7+i],s)
put(ia,W[12],cs)
ia*=10**((-14-lufs(ia))/20)
def sf(n):
    x=load(SFXD+n+".wav"); return x/(np.max(np.abs(x))+1e-9)
LT=json.load(open("lw.json"))
def wt(line,idx): return tstarts[line]+LT[7+line][idx]["s"]
T=tstarts
# clips (end, src_start): sofa+sala, cozinha, varanda, banheiro, quarto, suite, CTA
cuts=[(T[1],14.0),(T[2],104/30),(T[3],9.0),(wt(3,3)-0.1,19.0),(wt(4,3)-0.15,23.3),(CTA0,29.0)]
lab=[("SALA DE ESTAR",HE,T[1]),("COZINHA",T[1],T[2]),("VARANDA GOURMET",wt(2,2)-0.1,T[3]),
     ("BANHEIRO",wt(3,1)-0.1,cuts[3][0]),("QUARTO",cuts[3][0],cuts[4][0]),("SUÍTE",wt(4,4)-0.1,CTA0-0.2)]
print("cuts",[(round(a,2),b) for a,b in cuts]); print("labels",[(n,round(a,2),round(b,2)) for n,a,b in lab])
vpk=np.max(np.abs(ia))
EV=[("fast-whoosh",mp(2.45),-13),("fast-whoosh",mp(5.65),-13),("fast-whoosh",mp(9.55),-13),("fast-whoosh",HE-0.08,-6),("dull-thud",HE,-9),("notification-ding",CTA0+0.05,-12)]
EV+=[("tick",a+0.0,-16) for n,a,b in lab]
s=np.zeros(N)
for n,t0,db in EV: put(s,sf(n)*vpk*10**(db/20),t0)
mus=load(MUS)[int(8*SR):int(8*SR)+N]; mus=np.pad(mus,(0,N-len(mus)))
mus*=10**((lufs(ia)-20-lufs(mus))/20)
env=np.sqrt(np.convolve(ia**2,np.ones(int(0.05*SR))/int(0.05*SR),mode='same'))
vo=(env>10**(-45/20)).astype(float); k=int(0.25*SR); vo=np.convolve(vo,np.ones(k)/k,mode='same')
mus*=10**(-3*vo/20)
fi=int(0.8*SR); fo=int(1.5*SR); mus[:fi]*=np.linspace(0,1,fi); mus[-fo:]*=np.linspace(1,0,fo)
mix=ia+s+mus
g=-14-lufs(mix); print("gain",g)
mix.astype(np.float32).tofile("mix_raw.f32")
subprocess.check_call(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","mix_raw.f32","-af",f"volume={g+float(os.environ.get('EXTRA',0))}dB,alimiter=limit=0.86:level=disabled:attack=3:release=60","-ar","48000","mix.wav"],stdin=subprocess.DEVNULL)
json.dump({"starts":starts,"sofa0":sofa0,"tstarts":tstarts,"cs":cs,"lab":lab,"CTA0":CTA0,"TOT":TOT,"HE":HE,"cuts":cuts,"tend":tend},open("plan.json","w"))
