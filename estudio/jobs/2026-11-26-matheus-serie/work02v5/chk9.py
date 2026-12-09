from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
for f in ("tts_raw/09.wav","tts/09.wav"):
    seg,_=m.transcribe(f,language="pt",word_timestamps=True,beam_size=5)
    print(f," ".join(f"{w.word.strip()}@{w.start:.2f}" for s in seg for w in s.words))
