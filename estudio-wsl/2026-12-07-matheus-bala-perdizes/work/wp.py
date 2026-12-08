from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("per.wav",language="pt",word_timestamps=True,beam_size=5)
print(" ".join(f"{w.word.strip()}@{w.start:.2f}-{w.end:.2f}" for s in seg for w in s.words))
