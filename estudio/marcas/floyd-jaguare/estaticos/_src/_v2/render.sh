# usage: render.sh file.html slide w h out.png
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
W="C:/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/987958c4-7862-42f1-9e85-cf4f45f41fde/scratchpad/work"
mkdir -p out
"$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --user-data-dir="$W/.chrome" --virtual-time-budget=4000 --window-size=$3,$4 --screenshot="$W/out/$5" "file:///$W/$1#$2" 2>/dev/null
