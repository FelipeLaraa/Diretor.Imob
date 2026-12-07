export PATH="$HOME/.local/bin:$PATH"
cd ~/.local/share/editonny/engine; ls tools | head -30; uv run python tools/person_cutout.py --help 2>&1 | tail -25
python3 -c "
import json;d=json.load(open('/home/felipe/Downloads/editonny/2026-11-09-erros/edit/transcripts/cut.json'));print({k:(v if k!='words' else v[:1]) for k,v in d.items() if k!='segments'})"
