for n in erros juros-corretor; do echo "== $n"; python3 -c "
import json
W=json.load(open('/home/felipe/Downloads/editonny/2026-11-09-$n/edit/transcripts/cut.json'))['words']; print(' '.join(f\"{w['text']}@{w['start']:.2f}\" for w in W)); print('END',W[-1]['end'])"; done
ls ~/.face-blur/bin | head -30; ~/.face-blur/bin/python -c "import mediapipe;print('mp',mediapipe.__version__)"; ls ~/Downloads/editonny/2026-11-09-erros/edit/regions | head
