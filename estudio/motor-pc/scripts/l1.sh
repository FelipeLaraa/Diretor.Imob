cd ~/Downloads/editonny/2026-11-12-floyd-jaguare
cat direcao.md | head -80; echo ======; cat criativo.md; echo =====; ls -la r1/edit r2/edit r3/edit; cat r3/edit/voz.vtt; ls ~/Downloads/editonny/marcas/floyd-jaguare 2>&1
for f in sdr/*.mp4; do echo $f; ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration -of csv=p=0 $f; done
ls ~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor/
