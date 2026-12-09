cd ~/.local/share/editonny/visuals/library/music
~/.local/share/editonny/engine/.venv/bin/python - <<'P'
import json
c=json.load(open("catalog.json"))
for t in c["tracks"]: print(t["id"],t["mood"],t["durationSeconds"],t["lufs"],t.get("fillAtSeconds"),t.get("bpm"),t.get("tags"))
P
ls hiphop
