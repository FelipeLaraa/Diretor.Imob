import numpy as np, json, wave
D="/home/felipe/Downloads/editonny/2026-11-27-levvi/"
SR=48000; TOT=20.0; V0=0.2
rng=np.random.default_rng(7)
def env(n,a,d): 
    t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def lp(x,fc):
    # one-pole lowpass
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0
    for i in range(len(x)): s=(1-a)*x[i]+a*s; y[i]=s
    return y
def hp(x,fc): return x-lp(x,fc)
def swish(dur=.28,f0=2500):
    n=int(dur*SR); x=rng.standard_normal(n)
    x=hp(lp(x,f0),500)
    t=np.arange(n)/SR; e=np.sin(np.pi*np.clip(t/dur,0,1))**2
    return x*e*0.9
def plop(f=520,dur=.18):
    n=int(dur*SR); t=np.arange(n)/SR
    fr=f*np.exp(-t*9)+140; ph=2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph)*env(n,.002,.045)*1.0
def crunch(dur=.22):
    n=int(dur*SR); x=np.zeros(n)
    for k in range(5):
        p=int(rng.uniform(0,dur*.6)*SR); m=int(.018*SR)
        b=hp(lp(rng.standard_normal(m),6500),1800)*np.exp(-np.arange(m)/SR/.006)
        x[p:p+m]+=b[:n-p]*rng.uniform(.5,1)
    return x*1.2
def sparkle(dur=.9,base=1500,n_notes=5):
    n=int(dur*SR); x=np.zeros(n)
    for k in range(n_notes):
        f=base*[1,1.25,1.5,2,2.5][k%5]; p=int(k*.07*SR); m=n-p
        t=np.arange(m)/SR
        x[p:]+=np.sin(2*np.pi*f*t)*env(m,.003,.16)*(.6**(k*.3))
    return x*.6
def ding(dur=.9,f=1320):
    n=int(dur*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*env(n,.004,.25)*.5
def tinkle():
    return crunch(.2)*.7+sparkle(.4,2200,3)*.4
def A(src): return 0.0
ev=[ (0.05,"c"),(1.88,"c"),(2.18,"s"),(2.7,"s"),(3.75,"s"),(4.2,"p"),(5.25,"s"),(6.0,"p"),(6.38,"t"),(7.1,"k"),(7.65,"p"),(8.85,"k2")]
out=np.zeros(int(TOT*SR))
def put(t,x,g):
    p=int(t*SR); x=x*g; out[p:p+len(x)]+=x[:len(out)-p]
for t,k in ev:
    if k=="c": put(t,swish(.2,3500),.6); put(t,crunch(),1.0)
    elif k=="s": put(t,swish(.26,2800)*rng.uniform(.8,1),0.9)
    elif k=="p": put(t+.05,plop(rng.uniform(450,620)),0.9); put(t-.05,swish(.18,3000),.35)
    elif k=="t": put(t,crunch(.2),.7); put(t,sparkle(.4,2200,3),.4)
    elif k=="k": put(t,sparkle(.6,2000,3),.45)
    elif k=="k2": put(t,sparkle(.7,2400,4),.4)
put(16.85,sparkle(1.2,1700,5),0.9); put(16.95,ding(1.0,1568),0.5)
out/= np.max(np.abs(out)); out*=0.16   # ~ -16 dBFS peak
o=wave.open(D+"w/sfx.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((out*32767).astype(np.int16).tobytes());o.close()

# ---------- ASS
V=json.load(open(D+"w/vmap.json"))["words"]
G="&H50AF4C&"; O="&H1F8AFF&"; W="&HFFFFFF&"
# chunks: (first_word_index, last_word_index, [(word, color)])
chunks=[(0,0,[("AQUI,",W)]),(1,3,[("TODOS OS NOSSOS",W)]),(4,5,[("PEDIDOS SÃO",W)]),(6,6,[("FEITOS",W)]),
 (7,8,[("NA HORA,",G)]),(9,10,[("COM PRODUTOS",W)]),(11,11,[("FRESQUINHOS",G)]),(12,14,[("E DE ",W),("QUALIDADE.",G)]),
 (15,17,[("FAÇA SEU ",W),("PEDIDO",O)]),(18,19,[("ATRAVÉS DO",W)]),(20,20,[("WHATSAPP",O)]),(21,22,[("OU PELAS",W)]),(23,23,[("PLATAFORMAS",W)]),
 (24,24,[("99FOOD",O)]),(25,26,[("E ",W),("IFOOD.",O)]),(27,27,[("ESPERAMOS",W)]),(28,29,[("SEU ",W),("PEDIDO.",O)])]
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
lines=[]; prev_end=0
starts=[max(V[c[0]][1]+V0-0.12,0.1) for c in chunks]
for i,c in enumerate(chunks):
    s=max(starts[i],prev_end) if i else 0.12
    if i+1<len(chunks): e=min(V[c[1]][2]+V0+0.15,starts[i+1]-0.02)
    else: e=19.35
    e=max(e,s+0.4)
    txt="".join(("{\c"+col+"}"+w) for w,col in c[2])
    lines.append(rf"Dialogue: 0,{ts(s)},{ts(e)},C,,0,0,0,,{{\an5\pos(540,1575)\q2\fad(50,70)\fscx86\fscy86\t(0,130,\fscx105\fscy105)\t(130,250,\fscx100\fscy100)}}{txt}")
    prev_end=e
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: C,Montserrat ExtraBold X,132,&H00FFFFFF,&H00FFFFFF,&H50202020,&H90000000,0,0,0,0,100,100,1,0,1,3,6,5,40,40,40,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
open(D+"w/subs.ass","w",encoding="utf-8").write(hdr+"\n".join(lines)+"\n")
print("\n".join(lines))
