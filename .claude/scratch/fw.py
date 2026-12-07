import json,sys
for c in ("IMG_9395","IMG_9398"):
    d=json.load(open(f"/home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/transcricao/{c}/transcripts/audio.json"))
    ws=d.get("words") or [w for s in d.get("segments",[]) for w in s.get("words",[])]
    print(c, " ".join(f"{w.get('word',w.get('text','')).strip()}@{w['start']:.2f}-{w['end']:.2f}" for w in ws))
