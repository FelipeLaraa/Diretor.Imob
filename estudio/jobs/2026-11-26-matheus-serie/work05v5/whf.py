from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("final_a.wav",language="pt",word_timestamps=True,beam_size=5)
print(" ".join(w.word.strip() for s in seg for w in s.words))
