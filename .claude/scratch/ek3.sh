O=~/Downloads/editonny/marcas/atmosfera-jaguare
python3 -c "import json;d=json.load(open('$O/kit.json'));print(d['pages'],d['images'],[f['name'] for f in d['fonts']]);print(d['colors']);print(d['logo_candidates'])"
SP=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/8a554996-4150-4c1a-8c14-5bace77fd647/scratchpad
ffmpeg -y -i "$O/paginas/p%02d.png" -vf "scale=240:-1,pad=240:340:0:0:white,tile=7x4" -frames:v 1 $SP/book_sheet.jpg 2>/dev/null; ls -la $SP/book_sheet.jpg
