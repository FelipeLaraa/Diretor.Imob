export PATH="$HOME/.local/bin:$PATH"
J="$HOME/Downloads/editonny/2026-11-05-teste-rapido"; E="$HOME/.local/share/editonny/engine"; T=$E/project-template
uv run --directory $E python helpers/captions.py --edit-dir $J/edit --from cut --max-words 3 --replace "10 contos=10 conto" 2>&1 | tail -2
python3 $T/build.py new $J/project --edit $J/edit --style dinamico 2>&1 | tail -3
cd $J/project && python3 -c "import json;d=json.load(open('project.json'));print(json.dumps(d,ensure_ascii=False)[:900])"
