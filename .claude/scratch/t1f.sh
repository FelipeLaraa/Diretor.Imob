export PATH=$HOME/.local/bin:$PATH
E=$HOME/.local/share/editonny/engine; J=$HOME/Downloads/editonny/2026-11-18-floyd-teste3d; mkdir -p $J/raw
S=/mnt/c/Users/Felipe/Downloads/floyd2/IMG_9471.MOV
ffprobe -v error -show_entries format=duration:stream_side_data=rotation -of compact "$S" | head -3
ffmpeg -v error -y -i "$S" -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:flags=lanczos,fps=30" -c:v libx264 -crf 17 -preset fast -c:a aac -b:a 192k $J/raw/sdr.mp4
ffprobe -v error -show_entries format=duration:stream=width,height -of compact $J/raw/sdr.mp4 | head -2
mkdir -p $J/tr; uv run --directory $E python helpers/transcribe.py $J/raw/sdr.mp4 --edit-dir $J/tr --language pt --no-prompt --force 2>&1 | tail -1
python3 -c "
import json,glob;f=glob.glob('$J/tr/transcripts/*.json')[0];w=json.load(open(f))['words']
print(' '.join(f\"{x['text']}@{x['start']:.1f}\" for x in w))"
