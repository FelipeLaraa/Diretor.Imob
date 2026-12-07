export PATH="$HOME/.local/bin:$PATH"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch)
J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare/r1
P0=$HOME/Downloads/editonny/2026-11-09-juros-corretor/project
rm -rf $J/project; cp -r $P0 $J/project; rm -rf $J/project/renders/* $J/project/compositions/scenes/*.html $J/project/assets/cut.mp4
cp $S/serie/fonts/Oswald.ttf $S/serie/fonts/BarlowCondensed-Bold.ttf $J/project/assets/fonts/
ls $J/project/assets/fonts $J/project/assets/sfx $J/project/assets
cd $HOME/.local/share/editonny/engine
mkdir -p $J/tr
ffmpeg -y -v error -i $J/edit/fala.mp4 -vn $J/tr/fala.wav
uv run python helpers/transcribe.py $J/edit/fala.mp4 --edit-dir $J/edit --language auto --prompt "Villa-Lobos, Marginal Pinheiros, Caixa, R\$ 800, financiamento, Jaguaré" 2>&1 | tail -5
ls -R $J/edit
