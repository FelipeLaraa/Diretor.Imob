W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
O=~/Downloads/editonny/2026-11-26-matheus-serie
cp $W/v03_nocrop.mp4 $O/03-ja-gasto-cabe-800.mp4
F=$O/03-ja-gasto-cabe-800.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,duration,nb_frames -of compact $F
ls -la $F
echo ---LOUD; ffmpeg -hide_banner -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:|LRA:)"
echo ---AUDIO extract; ffmpeg -y -loglevel error -i $F -vn -ac 1 -ar 16000 $W/final_a.wav
echo ---SILENCE voice-only; ffmpeg -hide_banner -i $W/voice.wav -af silencedetect=n=-38dB:d=0.12 -f null - 2>&1 | grep silence_duration | sed 's/.*silence_end: \([0-9.]*\).*duration: \([0-9.]*\)/end \1 dur \2/'
echo ---SCENE; ffmpeg -hide_banner -i $F -vf "select='gt(scene,0.08)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]* .*" | cut -c1-30 | head -20
echo ---SCENEMAX
ffmpeg -hide_banner -i $F -vf "select='gte(scene,0)',metadata=print:file=-" -an -f null - 2>/dev/null | grep scene_score | sed 's/.*=//' | sort -r | head -5
PY=~/.local/share/editonny/engine/.venv/bin/python
cat > $W/whf.py <<'EOT'
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
seg,_=m.transcribe("final_a.wav",language="pt",word_timestamps=True,beam_size=5)
print(" ".join(w.word.strip() for s in seg for w in s.words))
EOT
cd $W; $PY whf.py
