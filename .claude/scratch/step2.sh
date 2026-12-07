J=~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002
cd $J/project
E=~/.local/share/editonny
grep -oE '"text": "[^"]*(brigad|tour)[^"]*"' ../edit/captions.json | head
SECONDS=0
uv run --directory $E/engine python $PWD/tools/person_cutout.py --edit $J/edit --start 20 --end 32.5 2>&1 | tail -15
echo "elapsed=$SECONDS"; ls -la assets/person.*
