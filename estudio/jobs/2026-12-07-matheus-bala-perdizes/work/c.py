import numpy as np, subprocess
x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i","per.wav","-f","f32le","-ac","1","-ar","16000","-"],stdin=subprocess.DEVNULL),dtype=np.float32)
fr=160; n=len(x)//fr
r=np.array([np.sqrt(np.mean(x[i*fr:(i+1)*fr]**2)) for i in range(n)])
th=10**(-40/20)*1; l=r>th
i=0;out=[]
while i<n:
    j=i
    while j<n and l[j]==l[i]: j+=1
    out.append(("S" if l[i] else "_",i/100,j/100)); i=j
print(" ".join(f"{k}{a:.2f}-{b:.2f}" for k,a,b in out if (k=="S" or b-a>=0.12)))
print(len(x)/16000)
