# Brief Nicole → editor — gato 3D → Perdizes (08/12). Roteiro APROVADO pelo Felipe (roteiro.md, não mudar texto).

Job: ~/Downloads/editonny/2026-12-08-gato-perdizes/ (in/gato-3d.mp4 1080x1920 30fps 15,2s sem áudio; roteiro.md)
Modelo a copiar: Reel bala v3, job ~/Downloads/editonny/2026-12-07-matheus-bala-perdizes/ — scripts work/audio4.py, video4.py, patch4.py, plan_v3.json, sub_v3.ass; decorado em in/perdizes.mp4; handoff/3-editor.md seção v3 (cortes, etiquetas, CTA, trilha). Reaproveite a receita inteira, troque só o gancho e a ordem do tour.

Receita fixa (igual bala v3):
- Voz: edge-tts pt-BR-AntonioNeural --rate=+25% (receita em ~/Downloads/editonny/2026-11-26-matheus-serie/work10v5/tts.sh), 100% voz IA.
- Pausas de 0,30 s entre frases; trilha HoliznaCC0 "Windows Down" baixa (-20 dB abaixo da voz, ducking), ding no card do CTA, cauda 1,0 s; -14 LUFS (ebur128). Nenhum buraco de silêncio.
- Legenda palavra-a-palavra embaixo y≈1420, igual sub_v3.ass. Etiquetas de cômodo no topo, mesmo estilo/cores da bala v3, 0,1 s antes da palavra.
- Encode crf17; se >30 MB, crf19 maxrate 6M. 30 fps.

Gancho (0–15,2 s, vídeo do gato inteiro, sem cortar): sincronizar as falas aos planos:
P1 0–2,6 "Todo mundo já ouviu que gato sempre cai de pé." / P2 2,6–5,7 "Mas ninguém te conta como ele faz isso no ar." / P3a 5,7–7,5 "Primeiro ele gira a frente do corpo…" / P3b 7,5–9,4 "…depois gira a parte de trás." / P4 9,6–11,5 "Patas pra baixo, olho no alvo…" / P5–P6 11,5–15,2 "…e ele escolhe exatamente onde vai cair:".
Se a fala ficar mais curta que o plano, ok (trilha cobre); se ficar mais longa, a fala manda, não estique o vídeo com congelamento — ajuste pausas. O gato termina mergulhando no sofá 3D.

Corte seco (fim do gato) → um plano do decorado (in/perdizes.mp4) ONDE APARECE O SOFÁ da sala (procure por frames; contact sheet com select='not(mod(n,30))'). Fala: "No sofá do decorado do Parque das Perdizes."
Tour: "Olha só essa sala." (sala/sofá) · "Do lado, a cozinha." · "Depois, a varanda gourmet, bem grande." · "Primeiro banheiro, primeiro quarto…" · "e o quarto com suíte, todo planejado, bem bonito." Etiquetas: SALA DE ESTAR, COZINHA, VARANDA GOURMET, BANHEIRO, QUARTO, SUÍTE. Imagem 1x contínua por cômodo (srcs da bala v3 servem: cozinha 3,5 / varanda 9,0 / sala 13,5 / banheiro 19,0 / quarto 23,3 / suíte 29,0 — confirme a sala com sofá).
CTA: card COMENTA / PERDIZES igual bala v3 (quadro da suíte congelado com zoom 5%), voz "Comenta PERDIZES que eu te mando as condições.", ding.
Meta ~30 s.

Entrega: final.mp4 + contact.jpg no job; handoff/3-editor.md com tempos reais (cortes, falas, LUFS, duração, tamanho). Confira os frames você mesmo (gancho sincronizado com a rotação, corte cai no sofá). Não publique nada.
