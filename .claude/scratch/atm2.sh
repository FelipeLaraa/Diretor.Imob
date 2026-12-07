export PATH="$HOME/.local/bin:$PATH"
B="$HOME/Downloads/editonny/2026-11-06-atmosfera"; E="$HOME/.local/share/editonny/engine"
python3 - <<'P'
import json
f='/home/felipe/Downloads/editonny/2026-11-06-atmosfera/edit/transcripts/cut.json'
d=json.load(open(f))
W=d['words'] if 'words' in d else None
segs=None
if W is None:
    W=[x for s in d['segments'] for x in s['words']]
fix={0:'APÊ',1:None,2:'NOVO'}
txt=[w['text'] for w in W]
def idx(t,start): return min(range(len(W)),key=lambda i:abs(W[i]['start']-start)+(0 if W[i]['text'].strip()==t else 99))
rep=[('A',0.0,'APÊ'),('P',0.32,None),('O',37.28,None),('NIP',37.44,'UNIP'),('Vila',39.66,'VILLA-LOBOS'),('Lobos',39.99,None),
     ('a',41.72,'é'),('AP',45.76,'APÊ'),('RIS,',45.98,'HIS,'),('a',55.51,None),('atmosfera,',55.60,'ATMOSFERA,')]
dele=[]
for t,s,n in rep:
    i=idx(t,s)
    if n is None: dele.append(i)
    else: W[i]['text']=n
for i in sorted(dele,reverse=True):
    if i>0: W[i-1]['end']=max(W[i-1]['end'],W[i]['end'])
    W[i]['_del']=1
if 'words' in d: d['words']=[w for w in W if not w.get('_del')]
else:
    for s in d['segments']: s['words']=[w for w in s['words'] if not w.get('_del')]
json.dump(d,open(f,'w'),ensure_ascii=False)
print('fixed')
P
uv run --directory $E python helpers/captions.py --edit-dir $B/edit --from cut --max-words 3 2>&1 | tail -1
cd $B/project
mkdir -p assets/sfx; cp $E/assets/sfx/woven/fast-whoosh.wav $E/assets/sfx/synthetic/pop.wav $E/assets/sfx/synthetic/tick.wav $E/assets/sfx/synthetic/coin.wav $E/assets/sfx/synthetic/cash.wav $E/assets/sfx/woven/dull-thud.wav $E/assets/sfx/woven/notification-ding.wav assets/sfx/
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch
python3 - <<'P'
import json
B='/home/felipe/Downloads/editonny/2026-11-06-atmosfera'
amp=open(B+'/amp.txt').read().strip()
h=open('atm.html',encoding='utf-8').read().replace('\r','').replace('"__AMP__"','"'+amp+'"')
open(B+'/project/compositions/scenes/atm.html','w',encoding='utf-8').write(h)
d=json.load(open(B+'/project/project.json'))
S=[]
for t in [6.5,13.7,20.8,29.5,37.2,45.5,55.0]: S.append(dict(file='assets/sfx/fast-whoosh.wav',at=t,db=-20))
for t in [2.9,22.5,24.85,31.2,32.8,33.65,34.6,35.55,37.25,41.6,49.1]: S.append(dict(file='assets/sfx/pop.wav',at=t+0.2,db=-22))
for t in [10.7,11.0,11.3,11.6]: S.append(dict(file='assets/sfx/coin.wav',at=t,db=-22))
for t in [18.2,38.0,39.4,40.3,42.4,49.9]: S.append(dict(file='assets/sfx/tick.wav',at=t,db=-24))
S+= [dict(file='assets/sfx/dull-thud.wav',at=27.15,db=-18),dict(file='assets/sfx/cash.wav',at=51.2,db=-20),dict(file='assets/sfx/notification-ding.wav',at=55.6,db=-18)]
d['sounds']=S
d['scenes']=[{'file':'compositions/scenes/atm.html','start':0,'end':60.0}]
d['animations']=[]
json.dump(d,open(B+'/project/project.json','w'),ensure_ascii=False,indent=2)
P
cd $B/project
python3 build.py compose 2>&1 | grep -iE "error|warn|ok:|sounds" | head
SECONDS=0
python3 build.py hf render --quality standard --output renders/v1b.mp4 2>&1 | grep -iE "^error|warn" | grep -v numpy | tail -4
echo "render=${SECONDS}s"; ls -la renders/v1b.mp4
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/c6841e72-759e-4511-94e3-c3593eedca61/scratchpad
ffmpeg -y -i renders/v1b.mp4 -vf "fps=1,scale=180:-1,tile=10x6" -frames:v 1 $O/atm_v1b.jpg 2>/dev/null
