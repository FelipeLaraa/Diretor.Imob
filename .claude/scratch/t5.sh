J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
python3 - <<PY
import json
for n in ("9395","9398"):
    d=json.load(open("$J/transcricao/IMG_%s/transcripts/audio.json"%n))
    print("==",n,list(d.keys()) if isinstance(d,dict) else type(d), d.get("language") if isinstance(d,dict) else "")
    segs=d.get("segments") or []
    for s in segs: print(round(s["start"],2),round(s["end"],2),s.get("text"))
    ws=d.get("words") or [w for s in segs for w in s.get("words",[])]
    print(" ".join("%s@%.2f"%(w.get("word",w.get("text")),w["start"]) for w in ws))
PY
for n in 9395 9398; do
echo == $n; ffmpeg -hide_banner -i $J/sdr/IMG_$n.mp4 -af "volumedetect,silencedetect=n=-35dB:d=0.4" -vn -f null - 2>&1 | grep -E "mean_vol|max_vol|silence_(start|end)"
ffmpeg -hide_banner -i $J/sdr/IMG_$n.mp4 -af "ebur128" -vn -f null - 2>&1 | grep -A3 "Summary" | head -8
# noise floor: quietest 0.5s RMS
ffmpeg -hide_banner -i $J/sdr/IMG_$n.mp4 -af "astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -vn -f null - 2>/dev/null | grep RMS | sed 's/.*=//' | sort -n | head -3 | tr '\n' ' '
echo
done
