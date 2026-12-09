from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
for f in ["t14/a.wav","tts_raw/14.mp3"]:
    seg,_=m.transcribe(f,language="pt",word_timestamps=True,beam_size=5)
    print(f," ".join(f"{w.word.strip()}@{w.start:.2f}" for s in seg for w in s.words))
