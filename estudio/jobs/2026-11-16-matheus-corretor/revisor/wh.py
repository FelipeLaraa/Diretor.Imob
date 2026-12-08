import glob,os
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
for f in sorted(glob.glob("/mnt/c/Users/Felipe/Downloads/Matheus/entrega/*.mp4")):
    b=os.path.basename(f)[:-4]
    segs,_=m.transcribe(f,language="pt",word_timestamps=True,vad_filter=False)
    with open(b+".words.txt","w") as fh:
        prev=None
        for s in segs:
            for w in s.words:
                gap="" if prev is None or w.start-prev<=0.3 else "  GAP %.2f"%(w.start-prev)
                fh.write("%6.2f-%6.2f %s (%.2f)%s\n"%(w.start,w.end,w.word,w.probability,gap)); prev=w.end
