ls -lt ~/Downloads/editonny | head -15
find ~/Downloads/editonny -maxdepth 4 -iname "*atmos*" | head -20
find ~/Downloads/editonny -newer ~/Downloads/editonny/marcas -name "*.mp4" -size +3M 2>/dev/null | head -20
