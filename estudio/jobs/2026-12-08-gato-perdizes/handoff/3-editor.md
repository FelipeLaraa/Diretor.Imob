# 3-editor — gato 3D -> Perdizes (08/12)
Arquivos: final.mp4 (26,5 MB, 1080x1920, 30 fps, crf19 maxrate 6M; crf17 deu 43 MB >30), contact.jpg. Scripts em work/ (audio.py, video.py, plan.json, mix.wav, sub.ass). Texto do roteiro intacto.
Duração 30,67 s (920 quadros). -14,1 LUFS (ebur128 no arquivo final), true peak -1,1 dBFS. silencedetect (-45 dB, 0,3 s): nenhum buraco.
## Falas (inicio s)
Gancho: 0,0 / 2,6 / 5,7 / 7,5 / 9,6 / 11,9 (termina 13,59). Todas cabem no plano; a fala 6 foi puxada pra 11,9 (brief 11,5) pra encurtar o silêncio antes do corte. Corte seco em 15,20 (gato inteiro, sem congelar) -> sala com sofá (src 14,0 do decorado). Voz do sofá 15,25-17,36.
Tour: Olha só essa sala 17,66 / cozinha 19,02 / varanda 20,45 / banheiro-quarto 22,76 / suíte 24,50 (termina 27,15). CTA: card 27,17, voz 27,52-29,66, cauda 1,0 s.
Cortes (tl / src): sala+sofá 15,20 / 14,0; cozinha 19,02 / 3,4; varanda 20,45 / 9,0; banheiro 22,76 / 19,0; quarto 23,72 / 23,3; suíte 24,83 / 29,0; CTA 27,17 (quadro 30,3 zoom 5%).
Etiquetas: SALA DE ESTAR 15,20-19,02 (entra no corte do sofá); COZINHA 19,02-20,45; VARANDA GOURMET 21,03-22,76; BANHEIRO 22,94-23,72; QUARTO 23,72-24,83; SUÍTE 25,06-26,97.
Áudio: SFX whoosh nas trocas de plano do gato (2,55 / 5,65 / 9,55), whoosh+thud no corte (15,2), tique por etiqueta, ding no CTA; trilha Windows Down -20 dB c/ ducking.
## Tempos reais
TTS 13 falas + trim ~1 min; Whisper por palavra ~2 min; mix áudio ~15 s; render 37-42 s por rodada; 4 rodadas (erros de script, tamanho crf17, ajuste de LUFS).
## Conferido nos frames
Gato: "gira a frente" (t=7) e "depois" (t=8) caem na rotação; olho/closeup em "exatamente" (12-13); sofá 3D em "cair" (14); corte em 15 cai no sofá laranja do decorado com etiqueta. Legenda y 1420, etiquetas no topo, 1 por vez.
## Desvios
Fala 6 em 11,9 e não 11,5. SALA DE ESTAR aparece já no sofá (15,2), não só em "essa sala". Gancho tem lacunas de voz de 0,5-1,3 s entre planos (cobertas por trilha+SFX; silencedetect não acusa).

## v2 (08/12) — consertos do HOLD do revisor
Arquivos: final_v2.mp4 (24,7 MB, 28,30 s, 30 fps, crf19 maxrate 6M, -14,0 LUFS, TP -1,1 dBFS, LRA 1,3), contact_v2.jpg, capa.png (still 0,50 s, ONDE ELE / CAI?), legenda-do-post.txt (título 1 do otimizador). v1 guardada em v1/ e work/*_v1.*.
Cortes no gato 3D (src, quadros 30 fps, cortes secos, nenhum pulo visível no contact/folhas 6 fps): 4,77-5,50 (plano aberto parado, 22q); 9,0-9,4 (andar, 12q); 11,2-11,6 (andar, 12q, extra pra fechar o vazio antes de "e ele escolhe"); 13,6-14,4 (grade vazia, 24q). Falas mapeadas pela fonte (mp() em audio.py), cada uma na mesma rotação: gira a frente 4,87 / parte de trás 6,70 / exatamente no close dos olhos / sofá 3D em "cair". HE 15,2 -> 12,87 s. Tour, CTA, trilha, legenda intactos (deslocados 2,33 s).
Voz do gancho (só TTS, -30 dB): maior vazio 0,53 -> ajustado a 0,47-0,51 após micro-ajustes de ~0,03-0,1 s nas falas 2,3; pausa antes de "No sofá" 1,7 -> 0,97 s. silencedetect -30 dB/0,3 s no mix do gancho: 0 buracos.
Duração 28,3 s (abaixo da faixa 30-40 s da voz IA; não enchi com silêncio, avisar o Felipe).
Tempo real: edição de plano/script ~4 min, 5 renders de ~32 s, capa ~2 min.
Armadilha nova: audio.py/video.py do WSL precisam do python do engine (~/.local/share/editonny/engine/.venv/bin/python), o python3 do sistema não tem numpy.
v2.1 (08/12): selfie do Matheus na entrada da cozinha removido: início da cozinha avançado de src 3,40 s (quadro 102) pra src quadro 104 (3,4667 s), 1º quadro sem selfie (quadros 99-103 = selfie). Entra no quadro 501 do final (16,70 s). Capa: gato 110 px mais baixo, "CAI?" sem tocar a pata. LUFS -14,0, TP -1,1.
