cd ~/.local/share/editonny/visuals/library/music
head -c 1500 catalog.json; echo; ls chill-beat; grep -il "vocal\|lyric" catalog.json; for f in upbeat/upbeat-blue-skies.mp3 calm/calm-windows-down.mp3; do ffprobe -v error -show_entries format=duration -of csv=p=0 $f; done
grep -i -A6 "blue-skies\|windows-down" catalog.json | head -30
