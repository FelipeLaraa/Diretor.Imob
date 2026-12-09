cat > ~/Downloads/editonny/2026-11-26-matheus-serie/handoff/3-editor-03.md <<'EOT'
# 3-editor · peça 03 "Já gasto, cabe 800?" (26/11)
Arquivo: ~/Downloads/editonny/2026-11-26-matheus-serie/03-ja-gasto-cabe-800.mp4
25,4 s · 1080x1920 · 30 fps (fps do decorado) · crf17 · 27,2 MB · -14,1 LUFS · pico -1,2 dBFS · LRA 1,2
Contact sheet 2 fps: .../contact/03.jpg

## Como foi feito
- Voz: edge-tts pt-BR-AntonioNeural (rate 0), 10 falas, pausas internas comprimidas (silenceremove), gap 0,04 s. Maior silêncio na voz 0,255 s.
- Fundo: decorado.mp4 de 3,5 s a 31,7 s, plano contínuo, 1,11x constante (framerate 30, lanczos). Zero corte seco (scene score máx 0,118, só transições animadas).
- Animação: página HTML determinística (Chromium, 762 PNG com alfa) + ffmpeg. Legenda no mesmo HTML (Oswald 700 104 px, sombra dupla, 1 palavra em tomate, y 1420).
- Áudio: voz (HP 90, +3 dB 3,2k, comp 3,5:1), trilha sintetizada 18 dB abaixo com ducking -7 dB, 17 SFX (whoosh, pop, tique, carimbo, ding) 10-12 dB abaixo do pico da voz, linear até -14 LUFS + limiter.
- Conferido: Whisper do final == legenda (Whisper escreve "R$ 800" e "AP"; legenda "R$ 800" e "APÊ").

## Defeito achado e consertado
- Reflexo do Matheus no espelho do banheiro (src 19,4 a 21,4 s, ~14,4 a 16,1 s no vídeo): painel do extrato cobre até 15,3 s; depois, patch de desfoque rastreado (crop+gblur com x por keyframes). Fim do tour cortado em 31,7 s para evitar o 2º reflexo (a partir de 32 s).
- Chip e número somado se sobrepunham em 16,6 s: virou fade cruzado.
- Balão: "R$ / 800?" quebrava linha; carimbo CABE cobria texto.

## Armadilhas novas
- python do Git Bash é stub: edições .py no WSL (python3) mesmo para arquivo no scratchpad.
- `cat > arquivo` sem heredoc no Git Bash trava o shell (stdin).
- wsl -d Ubuntu -- bash ~/x.sh com ~ no Git Bash expande para C:/Users; usar bash -c "bash ~/x.sh".
- Tour de decorado do Matheus tem o corpo dele no espelho do banheiro (19,4-21,4 s e 32+ s da fonte): cobrir ou cortar.

## Não cumprido / limites
- Fonte do decorado é 576x1024: sobe 1,875x, imagem macia (limite do bruto).
- Tour em 1,11x (não 1x) para caber em 25,4 s. Voz fecha em 23,0 s + 2,4 s de CTA parado.
- Patch de desfoque do espelho é retangular, aparece como "vidro fosco" ~15,5-16 s.
- Trilha é sintetizada (sem biblioteca de música no estúdio): simples.
- Quadro-chave: número sozinho 0,1-1,9 s, frase (balão) depois, como pedido. Sem cópia no Drive/Downloads do Windows (aguarda G4).
- Tempo real: voz+Whisper ~6 min; HTML/frames ~25 min de autoria + 1 min por render; áudio ~1 min; composição ~1,5 min.
EOT
