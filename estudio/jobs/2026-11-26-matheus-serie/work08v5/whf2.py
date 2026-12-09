from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("final_a.wav",language="pt",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
for s in seg: print(round(s.start,2),round(s.end,2),s.text)
