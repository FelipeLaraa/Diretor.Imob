O=~/Downloads/editonny/2026-11-10-erros-esfera; B=~/Downloads/editonny/2026-11-10-erros-story-esfera/story-esfera.mp4
mkdir -p ~/Downloads/editonny/2026-11-10-erros-story-esfera-v2; OUT=~/Downloads/editonny/2026-11-10-erros-story-esfera-v2/Atmosfera-3Erros-Story-Esfera-v2.mp4
ffmpeg -y -i $B -framerate 24 -itsoffset 33.6 -i $O/mini2/%04d.png -filter_complex "[0:v][1:v]overlay=40:390:eof_action=pass[v]" -map "[v]" -map 0:a -c:v libx264 -crf 28 -preset medium -c:a copy -movflags +faststart $OUT 2>&1 | tail -1
cp $OUT /mnt/c/Users/Felipe/Downloads/; ls -la /mnt/c/Users/Felipe/Downloads/Atmosfera-3Erros-Story-Esfera-v2.mp4
cat >> ~/Downloads/editonny/marcas/atmosfera-jaguare/kit.md <<'MD'

## Formato aprovado — vídeo de corretor Atmosfera (Felipe, 2026-11-10)
**STORY + ESFERA.** Rosto em tela cheia no gancho e no CTA; meio = tour do decorado + corretor no celular estilo Story (scratch/serie/jcompst.py FACE="140 340 600" + scratch/story.py, sem texto "corretor", barrinhas 6px).
Esfera do logo (capa do book) em 3 pontos, montada no ffmpeg (scratch/sphere.sh, camadas PNG 24fps em 2026-11-10-erros-esfera/):
1. **Porta** — ~0,5s antes do corte rosto→decorado: cresce sobre o rosto, atravessa o ATMOSFERA, revela o tour (1,1s).
2. **Metrô** — do início da fala "tudo perto/aqui" até o fim da linha: mini esfera r54 no ponto ATMOSFERA (x120 y470), **contorno ouro #f6a217 fixo 5px** + pulso (camada mini2/).
3. **Fim** — ~0,9s finais, depois do "comenta ATMOSFERA": esfera fecha, fundo navy, cartão final.
Regra: imagem real (decorado/cômodo) sempre vence; esfera só onde não há foto.
MD
tail -3 ~/Downloads/editonny/marcas/atmosfera-jaguare/kit.md
