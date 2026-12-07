export PATH=$HOME/.local/bin:$PATH
J=$HOME/Downloads/editonny/2026-11-18-floyd-teste3d; P0=$HOME/Downloads/editonny/2026-11-09-erros/project
rm -rf $J/project; cp -r $P0 $J/project; rm -rf $J/project/renders/* $J/project/assets/person.* $J/project/compositions/scenes/*.html
cd $J/project; SECONDS=0
python3 tools/person_cutout.py --edit $J/edit --start 0 --end 5.6 2>&1 | tail -3
echo "cut=${SECONDS}s"; ls -la assets/person.webm
