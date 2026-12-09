cd /home/felipe/Downloads/editonny/2026-12-07-matheus-bala-perdizes/work
P=~/.local/share/editonny/engine/.venv/bin/python
sed 's/range(1,8)/range(1,7)/;s#tts_raw/{n:02d}.wav#tts_raw/t{n}.wav#;s#tts/{n:02d}#tts/t{n}#g' trim.py > trim_t.py
sed 's/range(7)/range(6)/;s#tts/{i+1:02d}.wav#tts/t{i+1}.wav#;s/lw.json/lw_t.json/' wl.py > wl_t.py
ls tts_raw | grep t[0-9]
$P trim_t.py
$P wl_t.py
