cd ~/Downloads/editonny/marcas/atmosfera-jaguare/imagens
ffmpeg -v error -y -i p05_x268.png -i p19_x429.png -filter_complex "[0]scale=-2:300[a];[1]scale=-2:300[b];[a][b]hstack" /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/a72cb0ac-3ac2-4ec2-bf25-7cf0af808a8c/scratchpad/im.jpg
