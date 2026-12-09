R=$(ls ~/Downloads/editonny/marcas/matheus/roteiros/05-*.md)
cp $R ${R}.bak-v1
cat > $R <<'EOT'
# 05 · Linha do tempo: "O mesmo dinheiro hoje e daqui 2 anos"
Vídeo · ~25-30 s · linha do tempo, 2 trilhos · SEM rosto · voz IA (edge-tts Antonio) + legenda + trilha
Roteiro v2 (aprovado pelo Felipe, 26/11). 1 fala = 1 movimento.

| # | Fala (voz IA) | O que aparece na tela |
|---|---|---|
| 1 | O mesmo dinheiro, hoje e daqui dois anos. | linha do tempo "hoje → 2 anos" (cartucho) |
| 2 | Hoje: oitocentos reais por mês. | "R$ 800/mês" na estação HOJE |
| 3 | Caminho um: vai pro rolê. | trilho de cima: estação rolê (copo) |
| 4 | E pro delivery. | estação delivery (sacola) |
| 5 | Dois anos depois, sumiu. | ícones somem; ramal termina em estação vazia |
| 6 | E você continua no aluguel. | placa "aluguel" no fim do ramal |
| 7 | Caminho dois: os mesmos oitocentos reais vão pra entrada do seu apê. | a linha tomate nasce em HOJE |
| 8 | Você adquire patrimônio. | estação PATRIMÔNIO, prédio isométrico sobe |
| 9 | Na obra, eles somam com o aluguel. | estação OBRA: aluguel + R$ 800 |
| 10 | Na chave, o aluguel some. | estação CHAVE: a etiqueta "aluguel" cai e some do mapa |
| 11 | E tem condições especiais até o Natal. | carimbo tomate "ATÉ O NATAL" |
| 12 | Me chama no direct. | estação final: stickman comemorando, fogos tomate e creme + cartão "ME CHAMA NO DIRECT" + bloco do @ |

TEXTO DO POST: Exemplo ilustrativo. Cada caso tem a sua conta: me chama no direct.
EOT
