D=$HOME/Downloads/editonny/marcas/parque-das-perdizes/site; mkdir -p $D; cd $D
B=https://cury.net/storage/images/products
i=0; for h in 6ab67a9bd931e 6ab67aac58e33 6ab67d931aaf8 6ab67e05c2369 6ab67e6c4f897 6ab67ea98187a 6ab67ec5348fc 6ab67f29aa28e 6ab67f8b01a63 6ab67fc6028aa 6ab67fe16ae0a 6ab6800fd59b5 6ab680d5d604c 6ab681110d792; do i=$((i+1)); curl -sL -o g$(printf %02d $i).jpg $B/gallery/$h.jpeg; done
i=0; for h in 6ab6966a93352 6ab69670e1307 6ab69677e0e40 6ab6967de4547; do i=$((i+1)); curl -sL -o p$i.jpg $B/plants/$h.jpeg; done
curl -sL -o logo.png https://cury.net/website/images/facelift/logo.png
for f in *; do echo "$f $(ffprobe -v error -show_entries stream=width,height -of csv=p=0 $f) $(stat -c%s $f)"; done
ffmpeg -y -v error -pattern_type glob -i 'g*.jpg' -vf "scale=320:-1:force_original_aspect_ratio=decrease,pad=320:240:(ow-iw)/2:(oh-ih)/2,tile=5x3" -frames:v 1 /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/0d3ff0cc-8c2b-4bd3-8171-3d586376927b/scratchpad/gal.jpg
ffmpeg -y -v error -pattern_type glob -i 'p*.jpg' -vf "scale=400:-1:force_original_aspect_ratio=decrease,pad=400:400:(ow-iw)/2:(oh-ih)/2,tile=4x1" -frames:v 1 /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/0d3ff0cc-8c2b-4bd3-8171-3d586376927b/scratchpad/pl.jpg
ls ~/Downloads/editonny/marcas/
