J="$HOME/Downloads/editonny/2026-11-05-teste-rapido"
python3 - <<"PY"
import json,os
J=os.path.expanduser("~/Downloads/editonny/2026-11-05-teste-rapido/edit")
S=[(0.0,1.35),(6.0,7.35),(8.75,9.95),(11.75,12.65),(13.05,14.75),(16.05,19.45),(20.05,24.95),(25.65,27.05),(29.75,34.75),(35.45,37.75)]
o=0;seg=[]
for i,(a,b) in enumerate(S):
    seg.append(dict(id=f"r{i+1:03d}",source="raw",src_start=a,src_end=b,out_start=round(o,3),out_end=round(o+b-a,3))); o+=b-a
json.dump(dict(fps=30.0,fps_str="30",width=1080,height=1920,duration=23.6,frames=708,video="cut.mp4",segments=seg),open(J+"/cut_timeline.json","w"),indent=1)
PY
