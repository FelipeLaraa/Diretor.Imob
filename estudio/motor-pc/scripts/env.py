import numpy as np, subprocess
raw=subprocess.run(["ffmpeg","-v","error","-i","/home/felipe/Downloads/editonny/2026-11-27-levvi/voz.ogg","-af","highpass=f=90","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
x=np.frombuffer(raw,dtype=np.float32)
h=320
r=np.array([np.sqrt(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)])
db=20*np.log10(r)
print("pct",np.percentile(db,[5,10,25,50,90]))
for thr in (-40,-45):
  print("thr",thr)
  low=db<thr; i=0; out=[]
  while i<len(low):
    if low[i]:
      j=i
      while j<len(low) and low[j]: j+=1
      if (j-i)*0.02>=0.15: out.append((round(i*.02,2),round(j*.02,2)))
      i=j
    else: i+=1
  print(out)
