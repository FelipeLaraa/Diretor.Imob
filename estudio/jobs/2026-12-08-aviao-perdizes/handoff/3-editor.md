# 3-editor — avião na esteira 3D -> Perdizes (08/12)
Arquivos: final.mp4 (18,1 MB, 1080x1920, 30 fps, 30,70 s, crf19 maxrate 6M), contact.jpg (1 quadro/s exato), capa.png, legenda-do-post.txt (conceito 1 do otimizador). Scripts em work/ (audio.py, video.py, plan.json, mix.wav, sub.ass). Texto do roteiro intacto (linha 4 do roteiro dividida em 2 TTS: "Só que o avião não anda pela roda." / "Quem empurra é o motor, contra o ar.").
Áudio: -14,0 LUFS, true peak -1,2 dBFS, LRA 1,5; silencedetect -45 dB/0,3 s: nenhum buraco. Voz Antonio +25%, trilha Windows Down -20 dB com ducking, whoosh nas trocas (4,68 / 9,52 / 13,98), whoosh+thud no corte, tique por etiqueta, ding no CTA.
## Gancho 3D (src quadros 30 fps): 0-142 | 142-287 (P3+P4 inteiros) | 287-337 (motor, cortado o fim) | 348-396 (rodas) | 396-432 (decola, corta o fim) | 457-486 (nuvens) | 512-538 (mergulho). Corte seco no decorado em 15,87 s (quadro 476). Cortes de tempo morto: P2 mantido inteiro, motor -0,37 s, decolagem -0,6 s, nuvens -0,9 s... sem pulo visível (contact/folha 12 q).
Falas (início s): 0,00 / 2,85 / 3,95 / 7,79 / 9,60 / 11,30 / 12,87 / 14,15 / 15,77 (varanda 15,91, 1º quadro 477 = varanda). Pausa antes do corte: 0,77 s (<=0,8). "motor" cai no close (P5 9,57); "gira mais rápido" nas rodas; "decola" 13,13 = saída do chão (src 13,5); "pousa direto" nas nuvens/mergulho.
Tour: Olha 18,43 / sala 19,92 / cozinha 21,55 / banheiro+quarto 22,90 / suíte 24,56; CTA card 27,20, voz 27,55. Cortes (tl/src): varanda 15,87/8,0 (src 8,0-12,05; começa no balcão com lavadora, não 9,0, pra caber a duração da fala); sala 19,92/14,0; cozinha 21,55/quadro 104 (sem selfie, conferido); banheiro 22,90/19,0; quarto 23,86/23,3; suíte 24,91/29,0; CTA quadro 30,3 zoom 5%.
Etiquetas: VARANDA GOURMET 15,87-19,92; SALA DE ESTAR; COZINHA; BANHEIRO; QUARTO; SUÍTE 25,12-27,00. 1 por vez, topo.
Capa: still src 14,05 s (avião inteiro, nariz à esquerda, no chão/saindo), ONDE ELE / POUSA?, branco+laranja #e0703a, contorno navy. Troquei o 14,50 do otimizador: nele o avião sai cortado à direita.
## Desvios / avisos
- "igual a gente na esteira da academia" cai com o homem já saindo de quadro (P3 acaba em 7,1); na tela só a esteira pequena ao fundo.
- Varanda dura 4,05 s e o final do clipe (src ~12) mostra a porta de vidro da sala.
- Peça 30,7 s (faixa 30-40 ok).
## Tempos reais
TTS 15 falas + trim ~36 s; Whisper por palavra 3 min 19 s; render ~40 s por rodada, 4 rodadas (LUFS -14,8 -> -14,3 -> -14,2 -> -14,0); capa 2 rodadas (~1 min).
Armadilha: contact com fps=1 mostra o quadro ~0,3 s adiante do rótulo; conferir sincronia com select='not(mod(n,30))'. Nada novo grave em armadilhas.md.
