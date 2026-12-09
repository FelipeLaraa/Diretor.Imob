cd ~/Downloads/editonny/2026-12-08-gato-perdizes/work
~/.local/share/editonny/engine/.venv/bin/python - <<'P'
import json,subprocess,numpy as np
SR=44100
P=json.load(open("plan.json"))
def load(p): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar",str(SR),"-"],stdin=subprocess.DEVNULL),dtype=np.float32).astype(float)
N=int(P["HE"]*SR)+SR; ia=np.zeros(N)
for i,s in enumerate(P["starts"]):
    x=load(f"tts/{i+1:02d}.wav"); a=int(s*SR); ia[a:a+len(x)]+=x[:N-a]
fr=int(0.01*SR); r=np.array([np.sqrt(np.mean(ia[i*fr:(i+1)*fr]**2)) for i in range(N//fr)])
loud=r>10**(-30/20)
i=0; end=int(P["HE"]*100)
first=np.argmax(loud); last=np.where(loud[:end])[0][-1]; print("voice",first/100,last/100)
while i<last:
    if not loud[i]:
        j=i
        while not loud[j]: j+=1
        if (j-i)>=15: print("gap",i/100,j/100,(j-i)/100)
        i=j
    else: i+=1
print("HE",P["HE"],"sofa",P["sofa0"],"pause before sofa",P["sofa0"]-last/100)
P
cd ..
ffmpeg -y -v error -i final_v2.mp4 -vf "fps=2,scale=216:384,tile=10x6" -frames:v 1 v2/contact_v2.jpg
ffmpeg -y -v error -ss 3.4 -t 7 -i final_v2.mp4 -vf "fps=6,scale=216:384,tile=12x4" -frames:v 1 v2/h1.jpg
ffmpeg -y -v error -ss 10 -t 4.5 -i final_v2.mp4 -vf "fps=6,scale=216:384,tile=12x3" -frames:v 1 v2/h2.jpg
cp v2/*.jpg /mnt/c/Users/Felipe/
