import json,sys
n=sys.argv[1]
w=json.load(open(f"/home/felipe/Downloads/editonny/2026-11-16-matheus-corretor/{n}/transcripts/audio.json"))["words"]
print(" ".join(f'{x["text"]}@{x["start"]:.2f}' for x in w))
