import json, os, subprocess, re
J=os.path.expanduser("~/Downloads/editonny/2026-12-07-matheus-bala-perdizes"); os.chdir(J+"/work")
P=json.load(open("plan_v2.json")); FPS=30
LW=json.load(open("lw.json")); LT=json.load(open("lw_t.json"))
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
words=[]
for ws,s0 in zip(LW[:6],P["starts"]):
    for w in ws: words.append([w["w"],s0+w["s"],s0+w["e"]])
for ws,s0 in zip(LT,P["tstarts"]):
    for w in ws: words.append([w["w"],s0+w["s"],s0+w["e"]])
for w in LW[6]: words.append([w["w"],P["cs"]+w["s"],P["cs"]+w["e"]])
FIX={"curva":"curvo","contando":"apontando","baranda":"varanda"}
words.sort(key=lambda x:x[1])
out=[]
for w,s,e in words:
    w=re.sub(r"[.,;:!?…]","",w).strip()
    if not w: continue
    out.append([FIX.get(w.lower(),w),s,e])
words=out
st=[max(0,s-0.05) for w,s,e in words]
for i,(w,s,e) in enumerate(words):
    nxt=st[i+1] if i+1<len(st) else e+0.4
    en=min(nxt,max(e+0.3,st[i]+0.18))
    words[i]=[w,st[i],en]
KEY={"DECORADO","PERDIZES"}
def rrect(w,h,r):
    k=r*0.55
    return (f"m {r} 0 l {w-r} 0 b {w-r+k} 0 {w} {r-k} {w} {r} l {w} {h-r} b {w} {h-r+k} {w-r+k} {h} {w-r} {h} "
            f"l {r} {h} b {r-k} {h} 0 {h-r+k} 0 {h-r} l 0 {r} b 0 {r-k} {r-k} 0 {r} 0")
NAVY="&H004D371A&"; GREEN="&H00346444&"; ORG="&H003A70E0&"
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 2","",
"[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: Cap,Anton,118,&H00FFFFFF,&H00FFFFFF,&H003A2412,&H00000000,0,0,0,0,100,100,0,0,1,10,0,5,40,40,0,1",
"Style: Lab,Barlow Condensed,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,3,0,1,0,0,5,0,0,0,1",
"Style: Cta,Oswald Bold,250,&H00FFFFFF,&H00FFFFFF,&H004D371A,&H00000000,1,0,0,0,100,100,2,0,1,0,0,5,0,0,0,1",
"Style: Shp,Oswald,20,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1","",
"[Events]","Format: Layer, Start, End, Style, Text"]
for w,s,e in words:
    u=w.upper(); c=r"{\1c"+ORG+"}" if u in KEY else ""
    A.append(rf"Dialogue: 5,{ts(s)},{ts(e)},Cap,{{\pos(540,1420)\fad(40,0)}}{c}{u}")
POP=r"\fscx85\fscy85\t(0,260,0.5,\fscx100\fscy100)"
for n,a,b in P["lab"]:
    wd=int(len(n)*40+120); h=124; cx=540; cy=330
    A.append(rf"Dialogue: 1,{ts(a)},{ts(b)},Shp,{{\an5\pos({cx},{cy})\p1\1c{NAVY}\3c{GREEN}\bord5\fad(120,120){POP}}}{rrect(wd,h,h//2)}{{\p0}}")
    A.append(rf"Dialogue: 2,{ts(a)},{ts(b)},Lab,{{\an5\pos({cx},{cy-2})\fad(120,120){POP}}}{n}")
a=P["CTA0"]; b=P["TOT"]; cx=540
A.append(rf"Dialogue: 1,{ts(a)},{ts(b)},Shp,{{\an5\pos({cx},650)\p1\1c{NAVY}\3c{GREEN}\bord6\fad(100,0){POP}}}{rrect(880,500,64)}{{\p0}}")
A.append(rf"Dialogue: 2,{ts(a)},{ts(b)},Cta,{{\an5\pos({cx},555)\fad(100,0){POP}}}COMENTA")
A.append(rf"Dialogue: 2,{ts(a)},{ts(b)},Cta,{{\an5\pos({cx},755)\1c{ORG}\fad(100,0){POP}}}PERDIZES")
open("sub_v2.ass","w").write("\n".join(A)+"\n")
fc=[]; labs=[]
fc.append("[0:v]fps=30,split=5[a0][a1][a2][a3][a4]")
for k,(s_,e_,ex) in enumerate([(0,181,""),(213,239,""),(243,273,""),(181,213,",tpad=stop=4:stop_mode=clone"),(273,375,"")]):
    fc.append(f"[a{k}]trim=start_frame={s_}:end_frame={e_},setpts=PTS-STARTPTS{ex}[p{k}]")
fc.append("[p0][p1][p2][p3][p4]concat=n=5:v=1:a=0,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[g]"); labs.append("[g]")
# tour clips: (tl_end_s, src_start_s). Each plays 1x from src_start.
CL=[(17.5,3.5),(20.0,9.0),(21.45,13.5),(22.7,19.0),(24.15,23.3),(P["CTA0"],29.0)]
n=len(CL)+1
fc.append(f"[1:v]fps=30,split={len(CL)+1}"+"".join(f"[b{i}]" for i in range(len(CL)+1)))
prev=P["TG"]; frames=[]
for i,(te,ss) in enumerate(CL):
    f=round(te*FPS)-round(prev*FPS); sf=round(ss*FPS); prev=te
    frames.append(f)
    fc.append(f"[b{i}]trim=start_frame={sf}:end_frame={sf+f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1,format=yuv420p[t{i}]"); labs.append(f"[t{i}]")
H=round((P["TOT"]-P["CTA0"])*FPS); hf=round(30.3*FPS)
fc.append(f"[b{len(CL)}]trim=start_frame={hf}:end_frame={hf+1},setpts=PTS-STARTPTS,scale=2160:3840:flags=lanczos,zoompan=z='1+0.05*on/{H}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={H}:s=1080x1920:fps=30,setsar=1,format=yuv420p[h]"); labs.append("[h]")
fc.append("".join(labs)+f"concat=n={len(labs)}:v=1:a=0[c]")
fc.append("[c]ass=sub_v2.ass:fontsdir=fonts[v]")
open("fc_v2.txt","w").write(";\n".join(fc))
print("frames",frames,"total",375+sum(frames)+H)
cmd=["ffmpeg","-y","-v","error","-i","../in/nagami.mp4","-i","../in/perdizes.mp4","-i","mix_v2.wav","-filter_complex_script","fc_v2.txt","-map","[v]","-map","2:a","-r","30","-c:v","libx264","-preset","slow","-crf",os.environ.get("CRF","17"),"-maxrate",os.environ.get("MAXRATE","50M"),"-bufsize","100M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest","../final_v2.mp4"]
subprocess.check_call(cmd,stdin=subprocess.DEVNULL)
print("ok")
