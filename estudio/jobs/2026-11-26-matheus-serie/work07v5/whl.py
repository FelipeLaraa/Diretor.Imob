import json
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
V=json.load(open("vtimes.json"));out=[]
for i,s0 in enumerate(V["starts"]):
    seg,_=m.transcribe(f"tts/{i+1:02d}.wav",language="pt",word_timestamps=True,beam_size=5,initial_prompt="Oitocentos reais, cem reais, delivery, inflação, gaveta, mercado, arroz, leite, gás, tijolo, endereço, apartamento, obra, juros.")
    ws=[{"w":w.word.strip(),"s":round(s0+w.start,2),"e":round(s0+w.end,2)} for s in seg for w in s.words]
    out.append(ws); print(i+1," ".join(f"{x['w']}@{x['s']}" for x in ws))
json.dump(out,open("words.json","w"),ensure_ascii=False)
