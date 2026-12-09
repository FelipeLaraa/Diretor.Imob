import json
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
out=[]
for i in range(6):
    seg,_=m.transcribe(f"tts/t{i+1}.wav",language="pt",word_timestamps=True,beam_size=5)
    ws=[{"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)} for s in seg for w in s.words]
    out.append(ws); print(i+1," ".join(f"{x['w']}@{x['s']}-{x['e']}" for x in ws))
json.dump(out,open("lw_t.json","w"),ensure_ascii=False)
