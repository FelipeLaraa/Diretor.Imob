cd $HOME/Downloads/editonny/marcas/parque-das-perdizes/site
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/0d3ff0cc-8c2b-4bd3-8171-3d586376927b/scratchpad
ffmpeg -y -v error -pattern_type glob -i 'g*.jpg' -vf "scale=320:200:force_original_aspect_ratio=decrease,pad=320:200:(ow-iw)/2:(oh-ih)/2,drawtext=text='%{n}':x=5:y=5:fontsize=28:fontcolor=yellow:box=1,tile=5x3" -frames:v 1 $O/gal.jpg
ffmpeg -y -v error -pattern_type glob -i 'p*.jpg' -vf "scale=480:300,tile=2x2" -frames:v 1 $O/pl.jpg
