cd ~/Downloads/editonny/2026-11-26-matheus-serie/work07; python3 -c "
import json
w=json.load(open('words_voice.json'))
print(' '.join(f\"{x['w']}@{x['s']}\" for x in w))
print(json.load(open('vtimes.json')))"
tail -3 ~/Downloads/editonny/2026-11-26-matheus-serie/work05/run2.log
