import os
os.chdir(os.path.expanduser("~/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work"))
def rep(s,o,n):
    assert o in s,o; return s.replace(o,n)
a=open("audio3.py").read()
a=rep(a,"TG=12.5; GAP=0.22; TGAP=0.5\nCTA0=26.5; TOT=30.5\n","TG=12.5; GAP=0.22; TGAP=0.30; TAIL=1.0\nMUS=os.path.expanduser('~/.local/share/editonny/visuals/library/music/calm/calm-windows-down.mp3')\n")
a=rep(a,"tstarts=[hook_end+0.35]","tstarts=[hook_end+0.30]")
a=rep(a,"cs=CTA0+0.35\n","CTA0=round(tend*FPS)/FPS; cs=CTA0+0.35\nTOT=-(-(cs+len(IAw[6])/SR+TAIL)*FPS//1)/FPS\n")
# labels
i=a.index("lab=[("); j=a.index("print(\"labels\"")
a=a[:i]+'''T=tstarts
cuts=[(T[1],5.2),(T[2],3.5),(T[3],9.0),(T[4],13.5),(wt(4,3)-0.1,19.0),(wt(5,3)-0.1+0.0,23.3),(CTA0,29.0)]
# cuts list holds (end_of_clip, src_start): clip0 ends at T[1]; clip1(stove) ends T[2]; ...
cuts=[(T[1],5.2),(T[2],3.5),(T[3],9.0),(T[4],13.5),(wt(4,3)-0.1,19.0),(wt(5,3)-0.15,23.3),(CTA0,29.0)]
# clip order: [kitchen tank, stove, varanda, sala, banheiro, quarto, suite]; ends: T1, T2, T3, T4, quarto-cut, suite-cut, CTA0
cuts=[(T[1],5.2),(T[2],3.5),(T[3],9.0),(T[4],13.5),(wt(4,3)-0.1,19.0),(wt(5,3)-0.15,23.3),(CTA0,29.0)]
lab=[("COZINHA",T[1],T[2]),("VARANDA GOURMET",wt(2,2)-0.1,T[3]),("SALA DE ESTAR",wt(3,3)-0.1,T[4]),
     ("BANHEIRO",wt(4,1)-0.1,cuts[4][0]),("QUARTO",cuts[4][0],cuts[5][0]),("SUÍTE",wt(5,4)-0.1,CTA0-0.2)]
'''+a[j:]
a=rep(a,'("pop",CTA0+0.05,-10)','("notification-ding",CTA0+0.05,-12)')
a=rep(a,"mix=ia+s\n","""# music: calm instrumental, 20 dB under voice (LUFS), ducking -3 dB while voice present
mus=load(MUS)[int(8*SR):int(8*SR)+N]
mus=np.pad(mus,(0,N-len(mus)))
mus*=10**((lufs(ia)-20-lufs(mus))/20)
env=np.sqrt(np.convolve(ia**2,np.ones(int(0.05*SR))/int(0.05*SR),mode='same'))
vo=(env>10**(-45/20)).astype(float)
k=int(0.25*SR); vo=np.convolve(vo,np.ones(k)/k,mode='same')
mus*=10**(-3*vo/20)
fi=int(0.8*SR); fo=int(1.5*SR)
mus[:fi]*=np.linspace(0,1,fi); mus[-fo:]*=np.linspace(1,0,fo)
mix=ia+s+mus
""")
a=a.replace("mix_raw3.f32","mix_raw4.f32").replace('"mix_v2.wav"','"mix_v3.wav"').replace('"plan_v2.json"','"plan_v3.json"')
a=rep(a,'"TG":TG}','"TG":TG,"cuts":cuts,"tend":tend}')
a=rep(a,"vpk=np.max(np.abs(ia))","vpk=np.max(np.abs(ia))\nprint('CTA0',CTA0,'TOT',TOT)")
open("audio4.py","w").write(a)
v=open("video3.py").read()
v=rep(v,'"plan_v2.json"','"plan_v3.json"').replace("sub_v2.ass","sub_v3.ass").replace("fc_v2.txt","fc_v3.txt").replace("../final_v2.mp4","../final_v3.mp4")
v=rep(v,"CL=[(17.5,3.5),(20.0,9.0),(21.45,13.5),(22.7,19.0),(24.15,23.3),(P[\"CTA0\"],29.0)]","CL=[tuple(c) for c in P[\"cuts\"]]")
v=rep(v,'mix_v2.wav','mix_v3.wav') if 'mix_v2.wav' in v else v
v=rep(v,'print("frames",frames,"total",375+sum(frames)+H)','print("frames",frames,"H",H,"total",375+sum(frames)+H)')
open("video4.py","w").write(v)
