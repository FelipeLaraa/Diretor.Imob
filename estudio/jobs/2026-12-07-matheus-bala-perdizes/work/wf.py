import json
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("mix_final.wav",language="pt",word_timestamps=True,beam_size=5)
ws=[{"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)} for s in seg for w in s.words]
json.dump(ws,open("fw.json","w"),ensure_ascii=False)
print(" ".join(f"{x['w']}@{x['s']}" for x in ws))
