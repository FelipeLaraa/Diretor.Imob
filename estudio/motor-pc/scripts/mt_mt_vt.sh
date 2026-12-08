for P in 05 07 13; do echo == $P; cat ~/Downloads/editonny/2026-11-26-matheus-serie/work$P/vtimes.json; echo; python3 -c "
import json
w=json.load(open('/home/felipe/Downloads/editonny/2026-11-26-matheus-serie/work$P/words_voice.json'))
print(' '.join(x['w']+'@'+str(x['s']) for x in w))"; done
