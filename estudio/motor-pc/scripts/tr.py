import json
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
segs,_=m.transcribe("/home/felipe/Downloads/editonny/2026-11-27-levvi/voz.ogg",language="pt",word_timestamps=True,vad_filter=False)
w=[]
for s in segs:
    for x in s.words: w.append([x.word.strip(),round(x.start,2),round(x.end,2)])
json.dump(w,open("/home/felipe/Downloads/editonny/2026-11-27-levvi/words.json","w"),ensure_ascii=False)
print(w)
