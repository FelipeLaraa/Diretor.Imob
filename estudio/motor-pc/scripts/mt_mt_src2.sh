cd ~/Downloads/editonny/2026-11-26-matheus-serie/work03
SRC=/mnt/c/Users/Felipe/Downloads/Matheus/bruto/decorado.mp4
rm -f m_*.jpg
for t in 18.5 19 19.5 20 20.5 21 21.5 22 22.5 31 31.5 32 32.5 33 33.5 34 34.5; do ffmpeg -y -loglevel error -ss $t -i $SRC -frames:v 1 -vf scale=288:512 m_$t.jpg; done
ffmpeg -y -loglevel error $(for t in 18.5 19 19.5 20 20.5 21 21.5 22 22.5 31 31.5 32 32.5 33 33.5 34 34.5; do echo -i m_$t.jpg; done) -filter_complex "hstack=inputs=9[a];[9:v][10:v][11:v][12:v][13:v][14:v][15:v][16:v]hstack=inputs=8[b];[a][b]vstack" -frames:v 1 msheet.jpg
cp msheet.jpg /mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6/scratchpad/msheet.jpg
