#!/bin/bash
P="$HOME/Downloads/editonny/2026-11-04-my-video/project/v001/project"
echo "=== conteudo project/ ==="
ls -la "$P"
echo "=== READMEs no projeto (qualquer nivel) ==="
find "$P" -maxdepth 2 -iname "README*" 2>/dev/null
echo "=== project.json chaves ==="
python3 -c "import json;d=json.load(open('$P/project.json'));print(list(d.keys()))" 2>/dev/null || echo "(sem project.json aqui)"
