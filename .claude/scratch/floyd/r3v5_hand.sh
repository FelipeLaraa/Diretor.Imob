cat >> ~/Downloads/editonny/2026-11-12-floyd-jaguare/handoff/3-editor.md <<'XX'

## Reel 3 v5 · Investidor — estáticos dentro do Reel (mapa + oferta R$ 800), 4 s a mais
- Arquivo (regravado): /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4 · 18,9 s · 4,9 MB (crf28) · -14,2 LUFS · pico -2,3 dBFS (loudnorm 2 passadas + limiter)
- Contact sheet: <job>/r3v2/contact-grande.jpg (11x4, 2 fps). Scripts: scratch/floyd/r3v2_*.py|sh (v4 em *_v4.bak) + r3v5_patch.py.
- Montagem: tour até 12,47 (igual v4) -> reel-mapa.png 12,47-14,47 (zoom 1,00→1,06) -> reel-800.png 14,47-16,47 (zoom) -> rosto do CTA (voz deslocada +4,0 s: Vem 16,5, COMIGO + ding 16,92). Transições fade de 5 frames (xfade) com whoosh em 12,47 e 14,47; moeda em 14,75 no carimbo R$ 800. SFX do CTA +4,0.
- Nos 4 s: sem legenda, sem Story, sem pino (os slides já são texto; legenda anterior encerra em 12,45), dim desligado.
- Trilha calm-morning-coffee (acervo) por baixo do vídeo TODO a ~-30 LUFS na mistura (fade in 0,6 / out 1,5) pra não ter silêncio seco nos 4 s. Desvio: o Reel não tinha trilha até a v4; ela passa a existir do início ao fim. Se o Felipe não quiser, tirar o -i do M no r3v2_final.sh (e aí os 4 s ficam só com SFX).
- Armadilha nova: loudnorm de 1 passada em mistura com 4 s só de trilha estourou o pico (+2,5 dBFS); usar 2 passadas (measured_*) + alimiter.
- Tempos: build 25 s · render 1 min 55 · final ~30 s.
XX
