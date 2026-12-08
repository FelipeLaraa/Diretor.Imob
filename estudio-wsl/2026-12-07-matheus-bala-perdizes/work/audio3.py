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
TG=12.5; GAP=0.22; TGAP=0.5
CTA0=26.5; TOT=30.5
IAw=[load(f"tts/{n:02d}.wav") for n in range(1,8)]
TW=[load(f"tts/t{n}.wav") for n in range(1,7)]
starts=[0.0]
for n in range(5): starts.append(starts[-1]+len(IAw[n])/SR+GAP)
hook_end=starts[5]+len(IAw[5])/SR
tstarts=[hook_end+0.35]
for n in range(5): tstarts.append(tstarts[-1]+len(TW[n])/SR+TGAP)
tend=tstarts[5]+len(TW[5])/SR
cs=CTA0+0.35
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
LW=json.load(open("lw_t.json"))
def wt(line,idx):  # start of word idx of tour line
    return tstarts[line]+LW[line][idx]["s"]
# (name, start, end) in timeline; word times from Whisper per line
lab=[("COZINHA",wt(1,2)-0.1,17.5),("VARANDA GOURMET",wt(2,2)-0.1,20.0),("SALA DE ESTAR",wt(3,3)-0.1,21.45),
     ("BANHEIRO",wt(4,1)-0.1,22.7),("QUARTO",wt(4,3)-0.1,24.15),("SUÍTE",wt(5,4)-0.1,26.3)]
print("labels",[(n,round(a,2),round(b,2)) for n,a,b in lab])
EV=[("fast-whoosh",2.08,-13),("fast-whoosh",3.5,-13),("fast-whoosh",6.0,-13),("dull-thud",6.06,-9),("fast-whoosh",6.86,-14),("SCR",9.1,-12),("fast-whoosh",TG-0.08,-6),("pop",CTA0+0.05,-10)]
EV+=[("tick",a,-16) for n,a,b in lab]
s=np.zeros(N)
for n,t0,db in EV:
    x=scr if n=="SCR" else sf(n)
    put(s,x*vpk*10**(db/20),t0)
mix=ia+s
g=-14-lufs(mix)
print("gain",g)
mix.astype(np.float32).tofile("mix_raw3.f32")
subprocess.check_call(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","mix_raw3.f32","-af",f"volume={g+float(os.environ.get('EXTRA',0))}dB,alimiter=limit=0.86:level=disabled:attack=3:release=60","-ar","48000","mix_v2.wav"],stdin=subprocess.DEVNULL)
json.dump({"starts":starts,"tstarts":tstarts,"cs":cs,"lab":lab,"CTA0":CTA0,"TOT":TOT,"TG":TG},open("plan_v2.json","w"))
