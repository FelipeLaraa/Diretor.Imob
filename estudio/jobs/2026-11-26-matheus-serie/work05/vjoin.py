import subprocess, json
GAP=0.04; LEAD=0.15; N=11
durs=[float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"tts/{i:02d}.wav"]).decode()) for i in range(1,N+1)]
starts=[]; t=LEAD
for d in durs:
    starts.append(round(t,3)); t+=d+GAP
json.dump({"starts":starts,"durs":durs,"voice_end":t-GAP},open("vtimes.json","w"))
cmd=["ffmpeg","-y","-loglevel","error"]
for i in range(1,N+1): cmd+=["-i",f"tts/{i:02d}.wav"]
fc=";".join(f"[{i}:a]adelay={int(s*1000)}:all=1[a{i}]" for i,s in enumerate(starts))
fc+=";"+"".join(f"[a{i}]" for i in range(N))+f"amix=inputs={N}:normalize=0:duration=longest[o]"
cmd+=["-filter_complex",fc,"-map","[o]","-ar","44100","-ac","1","voice.wav"]
subprocess.check_call(cmd)
