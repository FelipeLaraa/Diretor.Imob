import numpy as np, subprocess, glob, os
SR=44100
def load(p): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar",str(SR),"-"]),dtype=np.float32).copy()
FR=int(0.01*SR); TH=10**(-38/20); MAXRUN=0.2; KEEP=0.15
for n in range(1,15):
    x=load(f"tts_raw/{n:02d}.wav")
    nf=len(x)//FR
    rms=np.array([np.sqrt(np.mean(x[i*FR:(i+1)*FR]**2)) for i in range(nf)])
    loud=rms>TH
    idx=np.where(loud)[0]; a=max(0,idx[0]-3); b=min(nf,idx[-1]+4)
    segs=[]; i=a
    while i<b:
        j=i
        while j<b and loud[j]==loud[i]: j+=1
        if (not loud[i]) and (j-i)*0.01>MAXRUN:
            k=int(KEEP*100); mid=(i+j)//2
            segs.append(x[(mid-k//2)*FR:(mid-k//2+k)*FR])
            print(n,"cut pause",(j-i)*0.01,"->",KEEP)
        else: segs.append(x[i*FR:j*FR])
        i=j
    y=np.concatenate(segs)
    # 8ms fades
    f=int(0.008*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
    open(f"tts/{n:02d}.f32","wb").write(y.astype(np.float32).tobytes())
    subprocess.check_call(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i",f"tts/{n:02d}.f32",f"tts/{n:02d}.wav"])
    os.remove(f"tts/{n:02d}.f32")
    print(n,"dur",round(len(y)/SR,2),"raw",round(len(x)/SR,2))
