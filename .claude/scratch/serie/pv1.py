import json,os,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.dirname(os.path.abspath(__file__))+"/pvseg.py").read())
B=os.path.expanduser("~/Downloads/editonny/"); J=B+"2026-11-10-preview-final"; os.makedirs(J+"/edit/transcripts",exist_ok=True)
SRC={"E":B+"2026-11-09-erros/edit/corretor_cut.mp4","J":B+"2026-11-09-juros-corretor/edit/corretor_cut.mp4"}
TR={k:json.load(open(B+f"2026-11-09-{n}/edit/transcripts/cut.json")) for k,n in (("E","erros"),("J","juros-corretor"))}
st,D=starts(); f=[]; 
for i,(s,a,b,_) in enumerate(SEGS):
    n={"E":0,"J":1}[s]; d=b-a
    f.append(f"[{n}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,setsar=1[v{i}];[{n}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-0.03}:d=0.03[a{i}]")
f.append("".join(f"[v{i}][a{i}]" for i in range(len(SEGS)))+f"concat=n={len(SEGS)}:v=1:a=1[v][a]")
r=subprocess.run(["ffmpeg","-y","-v","error","-i",SRC["E"],"-i",SRC["J"],"-filter_complex",";".join(f),"-map","[v]","-map","[a]","-r","30","-c:v","libx264","-crf","16","-preset","fast","-g","30","-c:a","aac","-b:a","192k",J+"/edit/corretor_cut.mp4"],capture_output=True,text=True); print(r.returncode,r.stderr[-400:])
FIX={"há":"a","lazeiro":"lazer","Vila-Lobos,":"VILLA-LOBOS,","para":"pra"}
W=[]
for i,(s,a,b,_) in enumerate(SEGS):
    for w in TR[s]["words"]:
        c=(w["start"]+w["end"])/2
        if a<=c<b:
            x=dict(w); x["start"]=max(0,w["start"]-a)+st[i]; x["end"]=min(b,w["end"])-a+st[i]; x["text"]=FIX.get(w["text"],w["text"]); W.append(x)
d=dict(TR["E"]); d["words"]=W; d["duration"]=D
json.dump(d,open(J+"/edit/transcripts/cut.json","w"),ensure_ascii=False); json.dump({"dur":D},open(J+"/dur.json","w"))
json.dump(W,open(J+"/words.json","w"),ensure_ascii=False)
print("D",D,len(W)); print(" ".join(f"{w['text']}@{w['start']:.2f}" for w in W))
