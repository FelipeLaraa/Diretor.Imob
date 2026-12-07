export PATH=$HOME/.local/bin:$PATH
S=/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie
for n in 1 2 3 4; do J=~/Downloads/editonny/2026-11-06-serie/v$n; mkdir -p $J
tr -d '\r' < $S/v$n.txt > $J/narracao.txt
edge-tts --voice pt-BR-AntonioNeural --rate=-6% -f $J/narracao.txt --write-media $J/voz.mp3 --write-subtitles $J/voz.srt 2>/dev/null
echo "== v$n $(ffprobe -v error -show_entries format=duration -of csv=p=0 $J/voz.mp3)"
awk 'NF' $J/voz.srt | paste - - - | cut -f2,3 | sed "s/ --> /-/"
done
