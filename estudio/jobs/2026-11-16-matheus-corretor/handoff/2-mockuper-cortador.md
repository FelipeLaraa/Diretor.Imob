# Handoff 2 · Nicole → editor · 2026-11-16-matheus-corretor

Job WSL: ~/Downloads/editonny/2026-11-16-matheus-corretor (bruto/v1..v4.MOV, 720x1280 SDR; vN/transcricao-marcada.md + vN/words.json; handoff/1b-reouvir.md).
Plano aprovado: /mnt/c/Users/Felipe/Downloads/Matheus/plano-matheus.md (LEIA INTEIRO: cortes, blocos e estáticos).
Kit: ~/Downloads/editonny/marcas/matheus/kit.md (espresso #2A1A13 · creme #FFF1DC · tomate #FF5233; fontes em marcas/matheus/fontes/).
**Legenda escolhida pelo Felipe: opção A, Oswald 700 104px**, +1px, line-height 1.08, branca, caixa alta, SEM contorno, sombra dupla do kit, 1 palavra-chave em tomate, centro y≈1420, ≤14 car./linha, 2–3 palavras, entra 0,2 s antes.
PULVERIZÁVEL: nenhum nome ou logo de empreendimento. Fato só da fala do Matheus.

## Entregas → /mnt/c/Users/Felipe/Downloads/Matheus/entrega/
1. `estaticos/` 6 moldes 1080×1920 (as variantes de texto por vídeo estão no plano): 01-entrada (R$ 500 / R$ 800) · 02-parcela (R$ 350 / R$ 300 / "MORANDO R$ 1.200") · 03-100-financiado-caixa · 04-ate-3-pessoas (2+2, e a variante balão "EU GANHO R$ 4.700, CONSIGO?") · 05-lazer (Barra Funda / Villa-Lobos) · 06-lugar (Barra Funda: Metrô Barra Funda · Allianz Parque · Marginal / Villa-Lobos: Parque Villa-Lobos). Feitos em HTML → PNG (Chromium do HyperFrames). Card no terço de cima (y 280–700); o meio-esquerda (x 0–300, y 900–1320) fica livre pro Story; a faixa da legenda (y 1330–1520) fica livre.
2. `Matheus-Reel1-Aluguel.mp4`, `Matheus-Reel2-SemCLT.mp4`, `Matheus-Reel3-VillaLobos.mp4`, `Matheus-Reel4-BarraFunda.mp4`: crf28, <30 MB, 1080×1920.
3. `posts/postA-1..3.png`, `posts/postB-1..3.png`: 1080×1350 (conteúdo no plano). Rosto de boca fechada (procure o quadro).

## Montagem (formato D, no ffmpeg; cena V2 só nos cards)
- Gancho e CTA: rosto em tela cheia (720 → 1080 com lanczos + unsharp leve). No meio: estático de fundo + Story do Matheus (vídeo do próprio trecho em sincronia, 210×373, raio 31, rotate −4°, sombra, x=10 y≈904, SEM moldura).
- Efeito por fala: cada estático entra no beat em que ele fala o dado (whoosh na entrada, pop no carimbo, tique na lista do lazer, ding no CTA). SFX −24 a −18 dB, voz −14 LUFS, pico −1.
- Carimbo: bloco tomate +4°, entra JÁ com o valor final (sem contador).
- CTA: rosto + pílula espresso "ME CHAMA" + bloco tomate "NO DIRECT".
- Reel 2: patinha tomate carimba ao lado do rosto em "meu cachorro, meu gato".

## Consertos de corte fechados (handoff/1b)
- v2: a frase da entrada (9,22–12,82) diz "quinze" no áudio. **Corte essa frase** e ponha no lugar a de v1 26,43–29,0 ("entradinha de apenas 500 reais"), com o Story mostrando v1 em sincronia nesse trecho.
- v1 e v3 sem CTA falado: use o CTA de v2 45,38–47,44.
- v4 começa com "...é morar": card no topo 0–1,9 s "QUER MORAR NA BARRA FUNDA PAGANDO BARATO?"; a legenda segue a fala.
- v1 renda: legenda e balão "R$ 4.700".
- v2: legenda "SEM SER CLT".
- Corte as muletas marcadas com ~~ e os silêncios >0,3 s.

## Quality gate (lições do Floyd: confira cada uma)
Legenda = Whisper do áudio FINAL, palavra por palavra (re-transcreva cada Reel pronto e compare) · nenhum buraco de voz >0,3 s até o fim do CTA · último quadro parado ≤0,4 s · 1 card por vez · nada em y<280 nem em x>850,y>1550 · nenhum contorno · acentos ok · imagem sem quadro tremido parado.
Grave contact sheet 2 fps por Reel e handoff/3-editor.md (arquivo, duração, LUFS, pico, maior gap). Não publica nada.
