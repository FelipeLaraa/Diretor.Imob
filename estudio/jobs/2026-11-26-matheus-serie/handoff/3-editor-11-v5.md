# 3-editor · peça 11 v5 (01/12) · Reforma não tem nada a ver comigo (telestrator)
Arquivo: ~/Downloads/editonny/2026-11-26-matheus-serie/11-mito-reforma-nao-me-afeta.mp4 (v4 em v4/). Contact: contact/11.jpg (1 quadro no meio de cada fala; a 15 é o card final). Base: work11v5 (ov/scene_tpl.html, anchors.py, audio6.py, render.sh).
- 1080x1920, 30 fps, crf17, 32,63 s, 14,0 MB. 15 falas, roteiro v5 sem mudança de texto.
- Voz edge-tts pt-BR-AntonioNeural --rate=+25%, pausas aparadas, respiro 0,2 s, voz termina em 30,66 s. silencedetect -35 dB d=0.3 no voice.wav: nada. Final (-45 dB d=0.25): nada.
- Áudio: -14,2 LUFS, pico -1,2 dBFS, LRA 1,2. Trilha upbeat-blue-skies (v4) + SFX: whoosh nas 2 panorâmicas e na saída pro card, pop, tique, thud (MITO, ATÉ O NATAL), ding, e 2 SFX sintetizados novos: "flash" (4 freezes) e "marker" (10 riscos).
- Whisper do final (até 30,7 s) = roteiro; diferenças: "Tem, sim," saiu "Tem? Sim."; "apê" saiu "AP"; "Comenta REFORMA" saiu "Comenta a reforma" (mesmo "a" das outras peças; conferir no ouvido). "Será?" soa inteiro (0,37 s, SFX do flash dessa fala 4 dB mais baixo).
- Selo AO VIVO/ANÁLISE agora em chip dentro da margem segura (y 236-306, x 120-960), junto com chip REFORMA TRIBUTÁRIA; some antes do card final.
- 1 movimento por fala: balão+stickman; 6 balões iguais com contador x6; freeze+flash; marcador risca tudo + MITO; prédio+engrenagem+selo NOVO e círculo (freeze); fila de 5 stickmen + seta + etiqueta; VOCÊ + seta (freeze, prédio acende); pan p/ 2 stickmen circulados (badges 1 e 2); planta abre + tique; relógio acelera, B corre; X no B e no relógio (freeze); "?" de marcador (freeze); tique grande no 1; carimbo ATÉ O NATAL; card final só letras.
- Margens: checagem por DOM de 490 quadros (passo 2): 0 violações reais (120 laterais, 220 topo, 1540 base; legenda 1300-1540). Sem faixa azul no rodapé (removi o rio do mundo da v4).
- Card final: COMENTA / REFORMA / que eu te chamo, sem legenda, 3 linhas sólidas em 0,28 s, cena sai inteira (0,2 s) antes. REFORMA em 200 px (220 passava da margem).
- Honestidade: sem data, sem percentual, sem "preço sobe"; ATÉ O NATAL é a condição.
- Pontos fracos: (1) "seta aponta pra câmera" da fala 7 é uma seta pra baixo + VOCÊ + halo no último da fila (não é seta em perspectiva); (2) fila de stickmen pequena (escala 0,8) e junta; (3) meio da cena (y 500-850) fica ar nas falas 8-14 além de badges/planta/relógio; (4) 4 freezes com flash é muito flash seguido; (5) Whisper "AP"/"a reforma"; (6) topo some por ~0,5 s só no pan do prédio pros stickmen (o chip do cabeçalho fica). Nada publicado.
Tempos: TTS+trim+junção+Whisper por fala ~6 min; cena (reescrita de 15 falas + 4 rodadas de ajuste de margem) = maior parte; render 980 quadros (14 workers) 2:51 + encode 0:52; medidas + Whisper final + contact ~2 min.

## Revisão (HOLD da Nicole, 01/12) — refeito
- Legenda: troca de bloco dentro da mesma fala agora é corte seco em opacidade cheia (fade só no 1º bloco de cada fala). Conferido no mp4 final nos quadros 25,3/25,5/25,7/25,9: "É SÓ COMEÇAR" aparece e "A ENTENDER AGORA." entra sem buraco.
- Flash só cobre o topo (y 0-1290, esmaecendo), nunca a legenda; branco dura 0,15 s; sem flash na saída do freeze.
- Freezes: 4 (fala 3 "Será?", 5 círculo do prédio, 7 VOCÊ, 11 X). Nas falas 6, 8 e 12 só o risco do marcador.
- Contact novo gerado do mp4 final, quadro a 60% de cada fala. Legenda legível em todas.
- mp4: 32,63 s, 14,0 MB, -14,2 LUFS, pico -1,2 dBFS, silencedetect voice -35/0.3 e final -45/0.25: nada. Whisper igual ao anterior.
