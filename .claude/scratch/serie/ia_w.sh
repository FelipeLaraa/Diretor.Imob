for n in 1 2; do ls ~/Downloads/editonny/2026-11-06-serie/v$n/edit/transcripts/; python3 -c "
import json,glob
f=sorted(glob.glob('/home/felipe/Downloads/editonny/2026-11-06-serie/v$n/edit/transcripts/*.json'))[0]
W=json.load(open(f))['words']; print(' '.join(f\"{w['text']}@{w['start']:.1f}\" for w in W))"; done
