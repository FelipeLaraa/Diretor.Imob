# r.sh file.html hash w h out.png
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
W="C:/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/93331961-18b1-42b6-bf73-b1b664bd8091/scratchpad/work"
mkdir -p "$W/out"
"$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --user-data-dir="$W/.chrome" --virtual-time-budget=5000 --window-size=$3,$4 --screenshot="$W/out/$5" "file:///$W/$1#$2" 2>/dev/null
