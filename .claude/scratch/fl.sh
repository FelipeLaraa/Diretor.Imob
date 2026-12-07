D=/mnt/c/Users/Felipe/Downloads/floyd2
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/5158c620-bddb-43a4-b93c-467425d21f1f/scratchpad
for f in IMG_9468 IMG_9471; do
ffprobe -v error -show_entries format=duration:stream=width,height,color_transfer -of compact "$D/$f.MOV" | head -2
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/$f.MOV")
ffmpeg -v error -y -i "$D/$f.MOV" -vf "fps=30/$d,zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=144:-1,tile=10x3" -frames:v 1 $O/$f.jpg 2>&1 | tail -1
done
