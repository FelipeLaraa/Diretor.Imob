import json,sys
n=sys.argv[1]
d=json.load(open(f"/home/felipe/Downloads/editonny/2026-11-16-matheus-corretor/{n}/transcripts/audio.json"))
w=d["words"];print(n,d["duration"],d["language"],len(w))
sents=[];cur=[]
for i,x in enumerate(w):
    cur.append(x)
    gap=(w[i+1]["start"]-x["end"]) if i+1<len(w) else 9
    if x["text"][-1:] in ".?!" or gap>0.6: sents.append(cur);cur=[]
if cur:sents.append(cur)
for s in sents: print(f'[{s[0]["start"]:.2f}-{s[-1]["end"]:.2f}] '+" ".join(t["text"] for t in s))
# gaps
print("gaps>0.5:",[(round(w[i]["end"],2),round(w[i+1]["start"]-w[i]["end"],2)) for i in range(len(w)-1) if w[i+1]["start"]-w[i]["end"]>0.5])
print("low prob:",[(x["text"],x["start"],x["prob"]) for x in w if x["prob"]<0.6])
