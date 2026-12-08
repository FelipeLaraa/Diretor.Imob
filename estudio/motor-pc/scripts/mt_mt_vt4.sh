O=~/Downloads/editonny/2026-11-26-matheus-serie
cat $O/voices.log
for P in $@; do echo == $P; cat $O/work$P/vtimes.json; echo; python3 -c "
import json
w=json.load(open('$O/work$P/words_voice.json'))
print(' '.join(x['w']+'@'+str(x['s']) for x in w))"; done
