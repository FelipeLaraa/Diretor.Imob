import numpy as np, subprocess, json, os
SR=44100; FPS=30
J=os.path.expanduser("~/Downloads/editonny/2026-12-08-aviao-perdizes"); os.chdir(J+"/work")
SFXD=os.path.expanduser("~/Downloads/editonny/2026-11-16-matheus-corretor/assets/sfx/")
def load(p,af=None):
    c=["ffmpeg","-v","error","-i",p]+(["-af",af] if af else [])+["-f","f32le","-ac","1","-ar",str(SR),"-"]
    return np.frombuffer(subprocess.check_output(c,stdin=subprocess.DEVNULL),dtype=np.float32).astype(np.float64)
def lufs(x):
    x.astype(np.float32).tofile("l.f32")
    r=subprocess.run(["ffmpeg","-hide_banner","-f","f32le","-ar",str(SR),"-ac","1","-i","l.f32","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True,stdin=subprocess.DEVNULL)
    return float([l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
TGAP=0.22; TAIL=1.0
MUS=os.path.expanduser('~/.local/share/editonny/visuals/library/music/calm/calm-windows-down.mp3')
W=[load(f"tts/{n:02d}.wav") for n in range(1,16)]
dur=lambda i: len(W[i])/SR
# picture segments (3D src frames @30)
SEG=[(0,142),(142,287),(287,337),(348,396),(396,432),(457,486),(512,538)]
HF=sum(b-a for a,b in SEG); C=HF/FPS
P3=142/FPS; P5=287/FPS; P6=(287+50-287+142+145)/FPS
P6=(142+145+50)/FPS; P7=(142+145+50+48)/FPS; P8=(142+145+50+48+36)/FPS
starts=[0.0,2.85,3.95,7.79,9.60,P6+0.07,P7+0.04,P8+0.12,C-0.10]
for i in range(8): assert starts[i]+dur(i)<starts[i+1]+1e-6,(i,starts[i]+dur(i),starts[i+1])
T=[starts[8]+dur(8)+TGAP]
for k in range(9,13): T.append(T[-1]+dur(k)+TGAP)   # T[0]=line10 ... T[4]=line14
tend=T[4]+dur(13)
CTA0=round(tend*FPS)/FPS; cs=CTA0+0.35
TOT=-(-(cs+dur(14)+TAIL)*FPS//1)/FPS
print("C",C,"starts",[round(s,2) for s in starts],"ends",[round(s+dur(i),2) for i,s in enumerate(starts)])
print("T",[round(t,2) for t in T],"tend",round(tend,2),"CTA0",CTA0,"cs",round(cs,2),"TOT",TOT)
N=int(TOT*SR)
def put(buf,x,t):
    i=int(t*SR); n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]
ia=np.zeros(N)
for i,s in enumerate(starts): put(ia,W[i],s)
for i,s in enumerate(T): put(ia,W[9+i],s)
put(ia,W[14],cs)
ia*=10**((-14-lufs(ia))/20)
def sf(n):
    x=load(SFXD+n+".wav"); return x/(np.max(np.abs(x))+1e-9)
LT=json.load(open("lw.json"))
def wt(line,idx): return T[line-9-1]+LT[line-1][idx]["s"]   # line = 1-based roteiro line 10..14
# tour clips: (end, src_start): varanda, sala, cozinha, banheiro, quarto, suite
b_end=wt(13,3)-0.1; q_end=wt(14,3)-0.15
cuts=[(T[0]-0.0+0,8.0)]
# varanda ends at sala line start (T[1]); sala ends at cozinha line start (T[2]) ...
cuts=[(T[1],264/30),(T[2],14.0),(T[3],104/30),(b_end,19.0),(q_end,23.3),(CTA0,29.0)]
lab=[("VARANDA GOURMET",C,T[1]),("SALA DE ESTAR",T[1],T[2]),("COZINHA",T[2],T[3]),
     ("BANHEIRO",T[3],b_end),("QUARTO",b_end,q_end),("SUÍTE",wt(14,4)-0.1,CTA0-0.2)]
print("cuts",[(round(a,2),b) for a,b in cuts]); print("labels",[(n,round(a,2),round(b,2)) for n,a,b in lab])
vpk=np.max(np.abs(ia))
EV=[("fast-whoosh",P3-0.05,-13),("fast-whoosh",P5-0.05,-13),("fast-whoosh",P8-0.05,-13),("fast-whoosh",C-0.08,-6),("dull-thud",C,-9),("notification-ding",CTA0+0.05,-12)]
EV+=[("tick",a,-16) for n,a,b in lab]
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
json.dump({"starts":starts,"tstarts":T,"cs":cs,"lab":lab,"CTA0":CTA0,"TOT":TOT,"HE":C,"cuts":cuts,"tend":tend,"SEG":SEG},open("plan.json","w"))
