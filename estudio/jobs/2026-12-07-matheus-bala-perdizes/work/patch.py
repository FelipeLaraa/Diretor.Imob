a=open("audio.py").read()
def rep(s,o,n):
    assert o in s,o; return s.replace(o,n)
a=rep(a,"segs=[(5.0,8.9),(10.4,11.55),(12.4,14.6),(15.2,16.8),(18.2,19.9),(22.9,24.6),(26.55,28.3),(31.7,34.3)]",
 "segs=[(5.0,7.95),(10.4,11.55),(12.4,13.0),(15.85,16.8),(18.2,19.9),(22.9,23.85),(26.6,28.0),(32.3,34.3)]")
a=rep(a,'LAB=[("COZINHA",6.40,7.10),("VARANDA GOURMET",7.14,8.9),("SALA DE ESTAR",14.2,16.8),("BANHEIRO",19.2,19.9),("QUARTO",23.2,24.6),("SUÍTE",27.4,28.3)]',
 'LAB=[("COZINHA",6.40,7.10),("VARANDA GOURMET",7.14,7.95),("SALA DE ESTAR",15.9,16.8),("BANHEIRO",19.2,19.9),("QUARTO",23.2,23.85),("SUÍTE",27.4,28.0)]')
a=rep(a,'("dull-thud",7.1,-9)','("dull-thud",6.06,-9)')
a=rep(a,'("fast-whoosh",8.08,-14)','("fast-whoosh",6.86,-14)')
a=rep(a,"mix=ia+mt+s","""w0=tl0[7]-0.15; w1=CTA0+0.1
s[int(w0*SR):int(w1*SR)]*=10**(-3/20)
mix=ia+mt+s""")
a=a.replace("mix_raw.f32","mix_raw2.f32").replace('"mix_final.wav"','"mix_v2.wav"').replace('"plan.json"','"plan_v2.json"')
open("audio2.py","w").write(a)
v=open("video.py").read()
v=v.replace('"plan.json"','"plan_v2.json"').replace('"lw.json"','"lw.json"').replace('"fw.json"','"fw2.json"').replace('"sub.ass"','"sub_v2.ass"').replace('sub.ass:','sub_v2.ass:').replace('"fc.txt"','"fc_v2.txt"').replace('"mix_final.wav"','"mix_v2.wav"').replace('"../final.mp4"','"../final_v2.mp4"')
v=rep(v,"""fc.append(f"[0:v]fps=30,trim=start_frame=0:end_frame={TGf},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[g]"); labs.append("[g]")""",
"""assert TGf==375
fc.append("[0:v]fps=30,split=5[a0][a1][a2][a3][a4]")
for nm,s_,e_,ex in [("p0",0,181,""),("p1",213,239,""),("p2",243,273,""),("p3",181,213,",tpad=stop=4:stop_mode=clone"),("p4",273,375,"")]:
    k=nm[1]
    fc.append(f"[a{k}]trim=start_frame={s_}:end_frame={e_},setpts=PTS-STARTPTS{ex}[{nm}]")
fc.append("[p0][p1][p2][p3][p4]concat=n=5:v=1:a=0,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[g]"); labs.append("[g]")""")
open("video2.py","w").write(v)
w=open("wf.py").read().replace("mix_final.wav","mix_v2.wav").replace("fw.json","fw2.json")
open("wf2.py","w").write(w)
