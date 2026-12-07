export PATH="$HOME/.local/bin:$PATH"; E="$HOME/.local/share/editonny/engine"
J=$HOME/Downloads/editonny/2026-11-09-juros-corretor; mkdir -p $J/raw
F=/mnt/c/Users/Felipe/Downloads/atm-corretor/juros.mov
SECONDS=0
ffmpeg -v error -y -i "$F" -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -crf 17 -preset fast -g 30 -c:a aac -b:a 192k $J/raw/corretor.mp4
echo "sdr ${SECONDS}s"
mkdir -p $J/edit0
uv run --directory $E python helpers/transcribe.py $J/raw/corretor.mp4 --edit-dir $J/edit0 --language pt --no-prompt --force 2>&1 | tail -1
python3 - <<P
import json
w=json.load(open('$J/edit0/transcripts/corretor.json'))['words']
print(' '.join(f"{x['text']}@{x['start']:.2f}" for x in w))
P
ffmpeg -v error -y -ss 20 -i $J/raw/corretor.mp4 -frames:v 1 -vf scale=360:-1 /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b23a4e0b-298e-40b0-b004-e5165f2f1e25/scratchpad/sdr20.jpg
