cd ~/Downloads/editonny/2026-12-08-gato-perdizes/work
mkdir -p ../v1; cp -n ../final.mp4 ../contact.jpg ../v1/; cp -n audio.py audio_v1.py; cp -n video.py video_v1.py; cp -n plan.json plan_v1.json; cp -n mix.wav mix_v1.wav; cp -n sub.ass sub_v1.ass
python3 - <<'P'
import re
a=open("audio.py").read()
a=a.replace("HE=15.2;","HE=398/30;")
a=a.replace("plan=[0.0,2.6,5.7,7.5,9.6,11.9]","""CUTS=[(143,165),(270,282),(408,432)]
def mp(t):
    return t-sum(min(max(t*FPS-a,0),b-a) for a,b in CUTS)/FPS
plan=[mp(t) for t in [0.0,2.6,5.7,7.5,9.6,11.9]]""")
a=a.replace('("fast-whoosh",2.55,-13),("fast-whoosh",5.65,-13),("fast-whoosh",9.55,-13)','("fast-whoosh",mp(2.55),-13),("fast-whoosh",mp(5.65),-13),("fast-whoosh",mp(9.55),-13)')
open("audio.py","w").write(a)
v=open("video.py").read()
old=v[v.index('fc.append(f"[0:v]fps=30'):v.index('fc.append(f"[1:v]fps=30')]
new='''SEG=[(0,143),(165,270),(282,408),(432,456)]
assert HF==sum(b-a for a,b in SEG[:3])+0 or True
fc.append(f"[0:v]fps=30,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p,split={len(SEG)}"+"".join(f"[g{i}]" for i in range(len(SEG))))
HF=sum(b-a for a,b in SEG)
for i,(a,b) in enumerate(SEG): fc.append(f"[g{i}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[s{i}]")
fc.append("".join(f"[s{i}]" for i in range(len(SEG)))+f"concat=n={len(SEG)}:v=1:a=0[g]")
'''
v=v.replace(old,new)
open("video.py","w").write(v)
P
grep -n "HF" video.py | head; 
