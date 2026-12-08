import json
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("voice.wav",language="pt",word_timestamps=True,beam_size=5)
W=[{"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)} for s in seg for w in s.words]
json.dump(W,open("words_voice.json","w"),ensure_ascii=False)
print(" ".join(f"{x['w']}@{x['s']}" for x in W))
