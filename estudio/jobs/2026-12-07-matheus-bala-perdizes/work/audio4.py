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
TG=12.5; GAP=0.22; TGAP=0.30; TAIL=1.0
MUS=os.path.expanduser('~/.local/share/editonny/visuals/library/music/calm/calm-windows-down.mp3')
IAw=[load(f"tts/{n:02d}.wav") for n in range(1,8)]
TW=[load(f"tts/t{n}.wav") for n in range(1,7)]
starts=[0.0]
for n in range(5): starts.append(starts[-1]+len(IAw[n])/SR+GAP)
hook_end=starts[5]+len(IAw[5])/SR
tstarts=[hook_end+0.30]
for n in range(5): tstarts.append(tstarts[-1]+len(TW[n])/SR+TGAP)
tend=tstarts[5]+len(TW[5])/SR
CTA0=round(tend*FPS)/FPS; cs=CTA0+0.35
TOT=-(-(cs+len(IAw[6])/SR+TAIL)*FPS//1)/FPS
print("hook starts",[round(s,2) for s in starts],"hook_end",round(hook_end,2),"tour starts",[round(s,2) for s in tstarts],"tour end",round(tend,2),"CTA voice",cs,"->",round(cs+len(IAw[6])/SR,2))
N=int(TOT*SR)
def put(buf,x,t):
    i=int(t*SR); n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]
ia=np.zeros(N)
for w,s in zip(IAw[:6],starts): put(ia,w,s)
for w,s in zip(TW,tstarts): put(ia,w,s)
put(ia,IAw[6],cs)
ia*=10**((-14-lufs(ia))/20)
def sf(n):
    x=load(SFXD+n+".wav"); return x/(np.max(np.abs(x))+1e-9)
tt=np.arange(int(0.8*SR))/SR
rng=np.random.default_rng(3)
scr=rng.standard_normal(len(tt))*(0.6+0.4*np.sin(2*np.pi*48*tt))*np.exp(-tt*3.2)
scr+=0.5*np.sin(2*np.pi*3100*tt)*np.exp(-tt*6)+0.3*np.sin(2*np.pi*4700*tt)*np.exp(-tt*8)
scr=np.convolve(scr,[1,-0.9])[:len(tt)]; scr/=np.max(np.abs(scr))
vpk=np.max(np.abs(ia))
print('CTA0',CTA0,'TOT',TOT)
LW=json.load(open("lw_t.json"))
def wt(line,idx):  # start of word idx of tour line
    return tstarts[line]+LW[line][idx]["s"]
# (name, start, end) in timeline; word times from Whisper per line
T=tstarts
cuts=[(T[1],5.2),(T[2],3.5),(T[3],9.0),(T[4],13.5),(wt(4,3)-0.1,19.0),(wt(5,3)-0.1+0.0,23.3),(CTA0,29.0)]
# cuts list holds (end_of_clip, src_start): clip0 ends at T[1]; clip1(stove) ends T[2]; ...
cuts=[(T[1],5.2),(T[2],3.5),(T[3],9.0),(T[4],13.5),(wt(4,3)-0.1,19.0),(wt(5,3)-0.15,23.3),(CTA0,29.0)]
# clip order: [kitchen tank, stove, varanda, sala, banheiro, quarto, suite]; ends: T1, T2, T3, T4, quarto-cut, suite-cut, CTA0
cuts=[(T[1],5.2),(T[2],3.5),(T[3],9.0),(T[4],13.5),(wt(4,3)-0.1,19.0),(wt(5,3)-0.15,23.3),(CTA0,29.0)]
lab=[("COZINHA",T[1],T[2]),("VARANDA GOURMET",wt(2,2)-0.1,T[3]),("SALA DE ESTAR",wt(3,3)-0.1,T[4]),
     ("BANHEIRO",wt(4,1)-0.1,cuts[4][0]),("QUARTO",cuts[4][0],cuts[5][0]),("SUÍTE",wt(5,4)-0.1,CTA0-0.2)]
print("labels",[(n,round(a,2),round(b,2)) for n,a,b in lab])
EV=[("fast-whoosh",2.08,-13),("fast-whoosh",3.5,-13),("fast-whoosh",6.0,-13),("dull-thud",6.06,-9),("fast-whoosh",6.86,-14),("SCR",9.1,-12),("fast-whoosh",TG-0.08,-6),("notification-ding",CTA0+0.05,-12)]
EV+=[("tick",a,-16) for n,a,b in lab]
s=np.zeros(N)
for n,t0,db in EV:
    x=scr if n=="SCR" else sf(n)
    put(s,x*vpk*10**(db/20),t0)
# music: calm instrumental, 20 dB under voice (LUFS), ducking -3 dB while voice present
mus=load(MUS)[int(8*SR):int(8*SR)+N]
mus=np.pad(mus,(0,N-len(mus)))
mus*=10**((lufs(ia)-20-lufs(mus))/20)
env=np.sqrt(np.convolve(ia**2,np.ones(int(0.05*SR))/int(0.05*SR),mode='same'))
vo=(env>10**(-45/20)).astype(float)
k=int(0.25*SR); vo=np.convolve(vo,np.ones(k)/k,mode='same')
mus*=10**(-3*vo/20)
fi=int(0.8*SR); fo=int(1.5*SR)
mus[:fi]*=np.linspace(0,1,fi); mus[-fo:]*=np.linspace(1,0,fo)
mix=ia+s+mus
g=-14-lufs(mix)
print("gain",g)
mix.astype(np.float32).tofile("mix_raw4.f32")
subprocess.check_call(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","mix_raw4.f32","-af",f"volume={g+float(os.environ.get('EXTRA',0))}dB,alimiter=limit=0.86:level=disabled:attack=3:release=60","-ar","48000","mix_v3.wav"],stdin=subprocess.DEVNULL)
json.dump({"starts":starts,"tstarts":tstarts,"cs":cs,"lab":lab,"CTA0":CTA0,"TOT":TOT,"TG":TG,"cuts":cuts,"tend":tend},open("plan_v3.json","w"))
