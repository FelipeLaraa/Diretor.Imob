export PATH="$HOME/.local/bin:$PATH"; E="$HOME/.local/share/editonny/engine"
S=$(ls -d /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/serie); cd "$S"
tr -d "\r" < pv1.py > pv1_lf.py; python3 pv1_lf.py
J=$HOME/Downloads/editonny/2026-11-10-preview-final; D=$(python3 -c "import json;print(json.load(open('$J/dur.json'))['dur'])")
cp $J/edit/corretor_cut.mp4 $J/edit/cut.mp4
python3 -c "
import json;D=$D;json.dump(dict(fps=30.0,fps_str='30',width=1080,height=1920,duration=D,frames=int(D*30),video='cut.mp4',segments=[dict(id='r001',source='raw',src_start=0,src_end=D,out_start=0,out_end=D)]),open('$J/edit/cut_timeline.json','w'))"
rm -rf $J/project; cp -r $HOME/Downloads/editonny/2026-11-09-juros-corretor/project $J/project; rm -rf $J/project/renders/*
ls $J/project $J/project/tools 2>&1 | head -30
cd $J/project; uv run --directory $E python $J/project/tools/person_cutout.py --help 2>&1 | tail -14
