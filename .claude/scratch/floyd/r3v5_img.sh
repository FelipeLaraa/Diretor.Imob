O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad
for n in mapa 800; do ffmpeg -y -v error -i ~/Downloads/editonny/marcas/floyd-jaguare/estaticos/reel/reel-$n.png -vf scale=360:-1 $O/sl-$n.png </dev/null; done
