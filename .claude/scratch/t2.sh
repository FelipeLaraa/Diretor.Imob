date +%s > /tmp/t0_floyd
J=~/Downloads/editonny/2026-11-12-floyd-jaguare
mkdir -p $J/sdr
for n in 9395 9398; do
ffmpeg -y -v error -i $J/bruto/IMG_$n.mov -map 0:v:0 -map 0:a:0 -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" -c:v libx264 -crf 16 -preset fast -c:a aac -b:a 192k $J/sdr/IMG_$n.mp4 && echo ok $n
done
ls -la $J/sdr
python3 ~/.local/share/editonny/scripts/editonny.py --help 2>&1 | head -40
