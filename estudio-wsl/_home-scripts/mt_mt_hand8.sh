O=~/Downloads/editonny/2026-11-26-matheus-serie
H=$O/handoff
cat > $H/3-editor-05.md <<'EOT'
# 3-editor · peça 05 v3 (falas novas, 26/11)
05-linha-do-tempo-2-anos.mp4 · 25,7 s · 1080x1920 · 30 fps · crf17 · 58,3 MB · -14,1 LUFS · pico -1,3 dBFS · LRA 0,8
Falas 9-10 novas ("Depois disso, o aluguel pode sumir e você pega a chave." / "E fechando até o Natal, tem condições especiais."); sem estação OBRA nem "aluguel + R$ 800". Estação CHAVE: a etiqueta "aluguel" cai do mapa e a chave entra; carimbo "ATÉ O NATAL" bate em "até". Etiquetas "HOJE" e "PATRIMÔNIO" saem de cena (fade) antes de a câmera as cortar na borda. CTA igual (stickman + fogos + cartão).
Silêncio máx 0,252 s; scene score máx 0,078; Whisper do final = legenda. Roteiro .md atualizado (backups .bak-v1/.bak-v2).
Contact sheet: contact/05.jpg
EOT
cat > $H/3-editor-07.md <<'EOT'
# 3-editor · peça 07 v3 (roteiro novo, 26/11)
07-dinheiro-parado-perde-valor.mp4 · 16,3 s · 1080x1920 · 30 fps · crf17 · 5,1 MB · -14,1 LUFS · pico -1,2 dBFS · LRA 0,9
Sem 4,63% e sem R$ 956 na tela e na fala. Mesmo quarto isométrico; a sacola de delivery sai da gaveta no 1º segundo (gancho), o calendário vira o ano ("R$ 40 / EM 1 ANO"), a sacola vai embora em "que some", "TODO ANO" faz mais 3 sacolas irem embora; depois nota -> prédio (entrada) com a chave; CTA espresso. Números entram já no valor final (sem rolagem). O 4,63% só no texto do post (roteiro .md atualizado, backup .bak-v1).
Silêncio máx 0,238 s; scene score máx 0,055; Whisper do final = legenda. Voz 14,8 s (mais curta que o rascunho de ~25 s).
Contact sheet: contact/07.jpg
EOT
cat > $H/3-editor-13.md <<'EOT'
# 3-editor · peça 13 "House flip" (26/11)
13-house-flip.mp4 · 26,2 s · 1080x1920 · 30 fps · crf17 · 56,6 MB · -14,2 LUFS · pico -1,1 dBFS · LRA 0,9
Transit-map igual à 05 (mesmo papel, câmera em perspectiva seguindo a caneta, linha tomate), mas a linha sobe em degraus de apê em apê: PLANTA (prédio pequeno com guindaste) -> OBRA (prédio maior, seta pontilhada com "?") -> VENDE (prédio maior, placa VENDIDO) -> MAIOR (prédio bem maior). Honestidade: "PODE VALORIZAR" no mapa, seta com "?", carimbo "NÃO É GARANTIDO" bate em "Não é garantido" (fala 5 obrigatória, com tags REGIÃO e MERCADO em "depende da região e do mercado"). Balança RENDA x PARCELA na fala 8. CTA: cartão grande + bloco do @ + stickman comemorando com fogos tomate/creme. Nenhum número na tela.
Silêncio máx 0,257 s; scene score máx 0,089; Whisper do final = legenda ("AP" = apê).
Contact sheet: contact/13.jpg
EOT
ls -la $O/*.mp4 | awk '{print $5, $9}' | sed 's#.*/##'; ls $O/contact
