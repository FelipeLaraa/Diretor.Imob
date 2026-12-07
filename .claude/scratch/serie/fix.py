import json,sys
R='/home/felipe/Downloads/editonny/2026-11-06-serie'
FX={1:[('Há',39.4,'A'),('há',41.4,'a'),('a',43.6,'é'),('a',48.4,None)],
    2:[('AP',0.4,'APÊ'),('à',22.0,'a'),('O',43.1,None),('NIP',43.3,'UNIP'),('é',43.5,None),('o',44.7,None),('SP',44.9,'USP'),('é',45.0,'a'),('Vila',46.2,'VILLA-LOBOS'),('Lobos',46.5,None),('é',46.9,'a'),('a',48.8,None)],
    3:[('Unip',32.5,'UNIP'),('Vila-Lobos',36.3,'Villa-Lobos'),('AP?',38.6,'APÊ?'),('a',50.7,None)],
    4:[('AP',4.8,'APÊ'),('Há',37.3,'A'),('a',49.7,None)]}
for n,rep in FX.items():
    f=f'{R}/v{n}/edit/transcripts/cut.json'; d=json.load(open(f)); W=d['words']
    for t,s,new in rep:
        i=min(range(len(W)),key=lambda i:abs(W[i]['start']-s)+(0 if W[i]['text'].strip()==t else 99))
        if W[i]['text'].strip()!=t: print('MISS',n,t,s); continue
        if new is None:
            W[i]['_del']=1
            if i>0: W[i-1]['end']=max(W[i-1]['end'],W[i]['end'])
        else: W[i]['text']=new
    for w in W:
        if w['text'].lower().startswith('atmosfera'): w['text']=w['text'].upper()
    d['words']=[w for w in W if not w.get('_del')]; json.dump(d,open(f,'w'),ensure_ascii=False)
print('fixed')
