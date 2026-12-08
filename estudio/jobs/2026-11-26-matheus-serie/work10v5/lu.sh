cd /home/felipe/Downloads/editonny/2026-11-26-matheus-serie
cp work10v5/out10.mp4 10-o-que-muda-imovel-novo.mp4
ffmpeg -hide_banner -i 10-o-que-muda-imovel-novo.mp4 -af ebur128=peak=true -f null - < /dev/null 2>&1 | grep -A8 "Summary" | grep -E "I:|LRA:|Peak:"
ls -la 10-o-que-muda-imovel-novo.mp4
