J=~/Downloads/editonny/2026-11-12-floyd-jaguare; cd $J/r1/edit
[ -f fala_v1.mp4 ] || cp fala.mp4 fala_v1.mp4
# segs: file start end
SEGS="0 0.30 1.79
0 1.95 12.70
1 6.58 10.40
1 10.62 10.95
1 11.26 12.44
1 12.84 13.54
1 13.76 14.29
1 14.49 15.60
0 12.85 15.75"
F=""; L=""; i=0
while read f s e; do
 d=$(awk -v a=$s -v b=$e "BEGIN{printf \"%.3f\", b-a}"); st=$(awk -v d=$d "BEGIN{printf \"%.3f\", d-0.012}")
 F="$F[$f:v]trim=$s:$e,setpts=PTS-STARTPTS,fps=30[v$i];[$f:a]atrim=$s:$e,asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st=$st:d=0.012[a$i];"
 L="$L[v$i][a$i]"; i=$((i+1))
 echo "seg$i src$f $s-$e dur=$d"
done <<< "$SEGS"
ffmpeg -v error -y -i $J/sdr/IMG_9398.mp4 -i $J/sdr/IMG_9395.mp4 -filter_complex "${F}${L}concat=n=$i:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset fast -c:a aac -b:a 192k fala.mp4 </dev/null
echo "nova fala: $(ffprobe -v error -show_entries format=duration -of csv=p=0 fala.mp4)s (antes 24.47)"
PY=$(ls ~/.local/share/editonny/engine/.venv/bin/python 2>/dev/null)
echo "py=$PY"
$PY - <<'PY'
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
segs,_=m.transcribe("/home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/r1/edit/fala.mp4",language="pt",word_timestamps=True)
ws=[w for s in segs for w in s.words]
print(" ".join(f"{w.word.strip()}@{w.start:.2f}" for w in ws))
gaps=[(ws[i].end,ws[i+1].start) for i in range(len(ws)-1) if ws[i+1].start-ws[i].end>0.3]
print("gaps>0.3s:",[(round(a,2),round(b,2)) for a,b in gaps])
PY
