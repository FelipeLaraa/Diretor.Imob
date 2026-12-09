import numpy as np, subprocess, json, wave
D="/home/felipe/Downloads/editonny/2026-11-27-levvi/"
SR=48000
subprocess.run(["ffmpeg","-y","-v","error","-i",D+"voz.ogg","-af",
 "highpass=f=90,afftdn=nr=12:nf=-38:tn=1,equalizer=f=3000:t=q:w=1:g=2.5,equalizer=f=250:t=q:w=1:g=-1.5,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=3,alimiter=limit=0.9",
 "-ac","1","-ar",str(SR),D+"w/voice_clean.wav"],check=True)
w=wave.open(D+"w/voice_clean.wav");x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
# pauses (old time): keep 0.1 each side, remove the middle
pauses=[(8.22,8.80),(13.64,14.16),(15.68,16.32)]
tail_cut=19.94+0.12
keep=[];pos=0.0;cuts=[]
for a,b in pauses:
    keep.append((pos,a+0.10)); pos=b-0.10; cuts.append((a+0.10,b-0.10))
keep.append((pos,tail_cut))
fade=int(0.008*SR)
out=[]
for a,b in keep:
    s=x[int(a*SR):int(b*SR)].copy()
    s[:fade]*=np.linspace(0,1,fade); s[-fade:]*=np.linspace(1,0,fade)
    out.append(s)
y=np.concatenate(out)
# fade out tail 60ms
y[-int(.06*SR):]*=np.linspace(1,0,int(.06*SR))
import wave as W
o=W.open(D+"w/voice_cut.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());o.close()
def mp(t):
    r=0.0
    for a,b in cuts:
        if t>=b: r+=b-a
        elif t>a: return a-r  # inside removed
    return t-r
words=json.load(open(D+"words.json"))
# manual fixes for loose whisper times
fix={"99Food":(14.16,15.68),"e#2":(16.32,16.55),"iFood.":(16.55,17.6)}
res=[]
seen_e=0
for wd,s,e in words:
    k=wd
    if wd=="e":
        seen_e+=1
        if seen_e==2: k="e#2"
    if k in fix: s,e=fix[k]
    res.append([wd,round(mp(s),3),round(mp(e),3)])
json.dump({"words":res,"dur":len(y)/SR,"cuts":cuts},open(D+"w/vmap.json","w"),ensure_ascii=False)
print(len(y)/SR);print(res)
