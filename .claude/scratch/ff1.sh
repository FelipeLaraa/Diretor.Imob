pkill -f "hf render" ; pkill -f chrome-headless
cd ~/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project
python3 -c "
import json;c=json.load(open('../edit/captions.json'))
print([x for x in c['cues'] if 20<x['start']<21])"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration assets/person.webm renders/cards_v9.mp4
cat assets/person.json | head -c 400; echo
ls assets/fonts
