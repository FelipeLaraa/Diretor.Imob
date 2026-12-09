cd ~/Downloads/editonny/2026-11-26-matheus-serie/work03
SRC=/mnt/c/Users/Felipe/Downloads/Matheus/bruto/decorado.mp4
ffmpeg -y -loglevel error -ss 3.5 -i $SRC -vf "fps=1,scale=216:384,tile=11x3" -frames:v 1 src_sheet.jpg
ffmpeg -hide_banner -ss 3.5 -i $SRC -vf "select='gt(scene,0.12)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*" | head
ls ~/.cache/hyperframes/chrome/*/*; ls ~/.npm/_npx/50e1605eff08e171/node_modules | head -30
