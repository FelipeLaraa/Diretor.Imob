export PATH="$HOME/.local/bin:$PATH"; E="$HOME/.local/share/editonny/engine"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie)
G="/mnt/c/Users/Felipe/Downloads/atm-corretor"
for pair in "erros:3-ERROS.MOV" "surpresas:SURPRESAS.MOV" "umdia:UM-DIA.MOV"; do
 N=${pair%%:*}; F=${pair#*:}; J=$HOME/Downloads/editonny/2026-11-09-$N; mkdir -p $J/raw $J/edit0
 ffmpeg -v error -y -i "$G/$F" -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -crf 17 -preset fast -g 30 -c:a aac -b:a 192k $J/raw/corretor.mp4
 uv run --directory $E python helpers/transcribe.py $J/raw/corretor.mp4 --edit-dir $J/edit0 --language pt --no-prompt --force 2>&1 | tail -1
 echo "== $N"; python3 - <<P
import json
w=json.load(open('$J/edit0/transcripts/corretor.json'))['words']
print(' '.join(x['text'] for x in w))
P
done
