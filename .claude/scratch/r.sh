B=~/Downloads/editonny/2026-11-06-atmosfera
python3 - <<'P'
import json
d=json.load(open('/home/felipe/Downloads/editonny/2026-11-06-atmosfera/edit/transcripts/cut.json'))
print(list(d.keys())[:8])
w=d.get('words') or [x for s in d.get('segments',[]) for x in s.get('words',[])]
print(w[0])
print(' '.join(f"{x.get('word',x.get('text','')).strip()}@{x.get('start',0):.2f}" for x in w))
P
ffmpeg -v error -i $B/voz.mp3 -ac 1 -ar 3000 -f s16le - | python3 -c "
import sys,array,math
a=array.array('h',sys.stdin.buffer.read());n=100
r=[math.sqrt(sum(v*v for v in a[i:i+n])/n) for i in range(0,len(a),n)]
m=max(r);print('AMP', ','.join(str(min(9,int(10*x/m*1.6))) for x in r)[:200], len(r))
open('/home/felipe/Downloads/editonny/2026-11-06-atmosfera/amp.txt','w').write(''.join(str(min(9,int(10*x/m*1.6))) for x in r))
"
