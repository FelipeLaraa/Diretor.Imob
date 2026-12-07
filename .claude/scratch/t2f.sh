export PATH=$HOME/.local/bin:$PATH
E=$HOME/.local/share/editonny/engine; J=$HOME/Downloads/editonny/2026-11-18-floyd-teste3d
mkdir -p $J/edit
ffmpeg -v error -y -ss 8.4 -i $J/raw/sdr.mp4 -t 5.6 -c:v libx264 -crf 16 -g 30 -af loudnorm=I=-14:TP=-1:LRA=11 -c:a aac $J/edit/cut.mp4
python3 -c "
import json;D=5.6;json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=168,video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$J/edit/cut_timeline.json','w'))"
ls $E/tools | grep -i cut; grep -n "add_argument" $E/tools/person_cutout.py | head; grep -n "person.webm\|out_dir\|assets" $E/tools/person_cutout.py | head
