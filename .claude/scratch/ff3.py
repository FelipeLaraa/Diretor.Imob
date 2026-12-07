import json,subprocess,os
P=os.path.expanduser('~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project')
A,Z=20.0,32.25
c=json.load(open(P+'/../edit/captions.json'))
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
ass=["[Script Info]","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV",
"Style: Cap,Anton,118,&H00FFFFFF,&H003A2412,&H00000000,0,10,0,5,40,40,0","","[Events]",
"Format: Layer, Start, End, Style, Text"]
for x in c['cues']:
    if x['end']<=A or x['start']>=Z: continue
    a,z=max(x['start'],A),min(x['end'],Z)
    ass.append(f"Dialogue: 0,{ts(a)},{ts(z)},Cap,{{\pos(540,1290)}}{x['text'].upper()}")
open('/tmp/prem.ass','w').write("\n".join(ass)+"\n")
segs=[('fachada.jpg',20.0,25.78),('planta.png',25.78,27.5),('jardim.jpg',27.5,28.55),('academia.jpg',28.55,29.3),('pet.jpg',29.3,30.6),('jardim.jpg',30.6,32.25)]
cmd=['ffmpeg','-y','-i',P+'/renders/cards_v9.mp4','-itsoffset',str(A),'-c:v','libvpx-vp9','-i',P+'/assets/person.webm']
for f,_,_ in segs: cmd+=['-loop','1','-framerate','24','-t','60','-i',P+'/assets/'+f]
fc=[];last='0:v'
for i,(f,a,z) in enumerate(segs):
    fc.append(f"color=white:s=1080x1920:r=24:d=60[w{i}];[{i+2}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=rgba[r{i}];[w{i}][r{i}]overlay[b{i}]")
    fc.append(f"[{last}][b{i}]overlay=enable='between(t,{a},{z})':shortest=1[o{i}]"); last=f'o{i}'
fc.append(f"[1:v]format=yuva420p[p];[{last}][p]overlay=x=0:y=0:eof_action=pass:enable='between(t,{A},{Z})'[q];[q]ass=/tmp/prem.ass:fontsdir={P}/assets/fonts[v]")
cmd+=['-filter_complex',';'.join(fc),'-map','[v]','-map','0:a','-c:v','libx264','-crf','18','-preset','fast','-c:a','copy','/tmp/prem_full.mp4']
r=subprocess.run(cmd,capture_output=True,text=True);print(r.returncode,r.stderr[-800:])
