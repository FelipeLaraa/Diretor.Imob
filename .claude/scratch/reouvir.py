import sys,os,subprocess
from faster_whisper import WhisperModel
J=os.path.expanduser("~/Downloads/editonny/2026-11-16-matheus-corretor")
segs=[("v1",9.0,11.8),("v1",13.7,17.3),("v2",0.4,4.5),("v2",9.2,12.9),("v4",0.0,1.9)]
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
out=[]
for v,a,b in segs:
    s=max(0,a-0.5);d=(b-a)+1.0
    f=f"/tmp/clip_{v}_{a}.wav"
    subprocess.run(["ffmpeg","-y","-v","error","-ss",str(s),"-t",str(d),"-i",f"{J}/bruto/{v}.MOV","-vn","-ac","1","-ar","16000",f],check=True)
    r=[]
    for bs in (10,):
        segsw,_=m.transcribe(f,language="pt",beam_size=bs,word_timestamps=True,condition_on_previous_text=False)
        ws=[w for sg in segsw for w in sg.words]
        r.append(" ".join(f"{w.word.strip()}({w.probability:.2f})" for w in ws))
    line=f"{v} {a}-{b} (clip {s:.1f}+{d:.1f}s): "+" | ".join(r)
    print(line);out.append(line)
open(J+"/handoff/1b-reouvir.md","w").write("# 1b reouvir (Whisper large-v3-turbo, beam 10, clipe com 0,5s de folga)\n"+"\n".join("- "+l for l in out)+"\n")
