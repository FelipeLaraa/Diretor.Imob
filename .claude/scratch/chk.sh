J=~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project
cd $J && ls; ls assets; ls ../edit | head -30; python3 -c "import json;d=json.load(open('project.json'));print(json.dumps(d.get('blocks')),len(d.get('animations',[])))"; ls tools 2>/dev/null | head; ls ~/.local/share/editonny/engine/tools | grep -i cut
