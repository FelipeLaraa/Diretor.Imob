J=~/Downloads/editonny/2026-11-12-floyd-jaguare
ls -la ~/Downloads/editonny/marcas/floyd-jaguare/estaticos/reel/
ls $J/r2/project/assets/ $J/r2/project/assets/sfx $J/r2/project/assets/music 2>/dev/null
ffprobe -v error -show_entries stream=codec_name,channels,sample_rate -of csv=p=0 $J/r3v2/edit/fala.mp4 </dev/null
