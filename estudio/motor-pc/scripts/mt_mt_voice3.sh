set -e
W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
cd $W
for n in 01 02 03 04 05 06 07 08 09 10; do
  ffmpeg -y -loglevel error -i tts/$n.mp3 -ar 44100 -ac 1 -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,silenceremove=stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB:stop_silence=0.08,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse" tts/$n.wav
  echo $n $(ffprobe -v error -show_entries format=duration -of csv=p=0 tts/$n.wav)
done
PY=~/.local/share/editonny/engine/.venv/bin/python
$PY vjoin.py
$PY wh.py
cat words_voice.json
ffmpeg -hide_banner -i voice.wav -af silencedetect=n=-40dB:d=0.2 -f null - 2>&1 | grep silence_
