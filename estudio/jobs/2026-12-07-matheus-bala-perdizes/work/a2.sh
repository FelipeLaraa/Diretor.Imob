cd ~/Downloads/editonny/2026-12-07-matheus-bala-perdizes
python3 - <<P
import json
w=json.load(open("work/fw.json"))
print(" ".join("%s[%.2f-%.2f]"%(x["w"],x["s"],x["e"]) for x in w))
P
cat work/wf.py | head -20
ffmpeg -hide_banner -i work/../in/perdizes.mp4 -af silencedetect=n=-35dB:d=0.3 -vn -f null - 2>&1 | grep -o "silence_[a-z]*: [0-9.]*" | paste -sd' '
