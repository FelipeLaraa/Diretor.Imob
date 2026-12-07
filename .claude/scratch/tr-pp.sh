J=~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor
E=~/.local/share/editonny
cd $E
python3 scripts/editonny.py inspect --json $J/edit/voz.mp4 > $J/edit/inspect.json 2>&1; echo inspect $?
S=$(date +%s)
python3 scripts/editonny.py helper transcribe $J/edit/voz.mp4 --edit-dir $J/edit --language auto --prompt "Cury, Palmeiras-Barra Funda, Parque das Perdizes, Barra Funda, beach tennis, pet place, Água Branca" 2>&1 | tail -15
echo SEG $(( $(date +%s)-S ))
ls $J/edit $J/edit/transcripts 2>/dev/null
