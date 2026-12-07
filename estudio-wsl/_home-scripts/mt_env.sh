which edge-tts python3 ffmpeg ffprobe
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames,pix_fmt:stream_side_data=rotation -of default=nw=1 /mnt/c/Users/Felipe/Downloads/Matheus/bruto/decorado.mp4
python3 -c "import edge_tts;print('edge ok')" 2>&1
~/.face-blur/bin/python -c "import cv2,PIL,numpy;print('cv ok')" 2>&1
for p in ~/.local/share/editonny/engine/.venv/bin/python; do $p -c "import faster_whisper;print('fw ok')"; $p -c "import edge_tts;print('edge in venv')" 2>&1|tail -1; done
ls ~/.cache/hyperframes/chrome 2>&1 | head
pip --version; ls ~/.local/bin | head -30
fc-list | grep -ci oswald
ls ~/Downloads/editonny/marcas/ ; ls ~/Downloads/editonny | head -30
ls ~/Downloads/editonny/marcas/*/ | head -40
