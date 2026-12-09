# Handoff 3 · Editora de execução · bala no tubo → Parque das Perdizes
Arquivos: final.mp4 (23,7 MB, 1080x1920, 30 fps, crf19 com maxrate 6M), contact.jpg (1 quadro/s, numerado), work/ (scripts audio.py, video.py, sub.ass, fc.txt).
Duração 32,9 s. Áudio −14,5 LUFS integrado, true peak −1,2 dBFS. Sem quadro preto.

## Blocos
- Gancho 3D 0–12,5 s: nagami.mp4 a 1x (fps 24→30), voz IA Antonio +25% (pausas longas cortadas, 0,22 s entre frases). Legenda palavra a palavra.
- Corte seco em 12,50 s (quadro 375), "decorado" fala em 12,51 s e a legenda DECORADO entra em 12,46 s. "Do Parque das Perdizes" (até 14,05 s) toca sobre a cozinha; voz do Matheus só entra em 13,97 s.
- Decorado 12,5–29,1 s (16,6 s), 8 recortes do perizes.mp4 (src 5,0–8,9 / 10,4–11,55 / 12,4–14,6 / 15,2–16,8 / 18,2–19,9 / 22,9–24,6 / 26,55–28,3 / 31,7–34,3); só o recorte da suíte usa imagem de src 29,2–30,95 com áudio de 26,55–28,3 (ele só narra, não aparece). Etiquetas no topo y=330: COZINHA 13,9 / VARANDA GOURMET 14,64 / SALA DE ESTAR 19,37 / BANHEIRO 22,37 / QUARTO 23,37 / SUÍTE 25,62. Pílula navy, borda verde, Barlow Condensed.
- CTA 29,1–32,9 s: quadro da suíte (src 30,0) congelado com zoom lento 5%; card "COMENTA / PERDIZES" (Oswald 700, PERDIZES #e0703a) com pop; voz IA a partir de 29,45 s (termina ~31,6 s).

## Conferência (contact sheet)
- "círculo perfeito" (4,9–5,6 s) cai na vista de cima; "te acertaria" (6,0–6,6) cai logo após o corte de cena 6,02 (homem de costas); caído 7,1–8,1 sobre "Mas não é isso que acontece"; "lateral do cano" 10,5–11,0 no close da bala (começa 9,1). Nenhuma parte de 3D foi desacelerada (a voz coube em 12,5 s dos 15,2 s; o fim do close foi descartado).
- Cortes de cena do nagami medidos: 2,10 / 3,52 / 6,02 / 7,10 / 8,10 / 9,10 (o roteiro dizia 2/4/6/7/8/9; o 4 s não é corte). Whoosh/impacto/raspado nesses tempos.
- Legenda y=1420 não encosta nas etiquetas nem no card (topo). Sem aviso na tela.

## Abaixo do ideal
- Duração 32,9 s (brief: 35–38). O tour enxuto deu 16,6 s e a voz do CTA acaba em ~31,6 s; esticar mais seria silêncio.
- Raspado metálico sintetizado (não há SFX no banco). Soa genérico.
- LUFS −14,5 (não −14,0): o limiter de pico (−1,2 dBFS) segura 0,5 dB.
- Texto da legenda do Matheus vem do Whisper no áudio final; "totalmente planejado" (a transcrição crua dava "também"). Vale o Felipe ouvir. Tempos das palavras dele ±0,2–0,3 s.
- Fonte do decorado 576x1024 ampliada ~1,9x: um pouco macia (lanczos + unsharp leve).
- Matheus aparece pequeno no espelho do banheiro da suíte (planos 28–29 s). Não removi.
- Ghost leve de crossfade de 40 ms entre palavras da legenda.
- crf19 (não 17): em crf17 o arquivo deu 42 MB, acima do limite de 30.

## Tempos de cada etapa
TTS+trim+Whisper das linhas ~3 min; análise do bruto ~2 min; áudio (mix) ~1 min; cada render ffmpeg ~40 s (rodei 6x, por correções); contact sheet ~3 s. Total ~35 min com iterações.

## Armadilhas novas
1. Python f-string não raw com ASS: `\a`, `\b`, `\f`, `\t`, `\1` viram caracteres de controle (\an5, \bord, \fad, \t(), \1c quebram sem erro). Sempre rf"" / r"".
2. `trim=start_frame/end_frame` conta quadros da fonte: em fonte 24 fps antes de `fps=30` dá 25% a mais. Colocar `fps=30` antes do trim.
3. `fps=1` no contact sheet arredonda e mostra quadro ~0,5 s adiantado. Usar `select='not(mod(n,30))'`.
4. Fontsize ASS de Anton/Oswald rende ~65% do esperado (ascent+descent). Oswald variável não pega \b1: gerar instância estática com `fontTools varLib.instancer wght=700 --update-name-table`.
5. crf17 em 3D + decorado a 33 s = 42 MB; com crf19 + maxrate 6M = 24 MB.

## v2 (voz IA 100%, sem áudio do Matheus)
Arquivos: final_v2.mp4 (24,7 MB, 1080x1920, 30 fps, crf19 maxrate 6M; crf17 deu 36,8 MB), contact_v2.jpg (select='not(mod(n,30))'). Scripts: work/audio3.py, work/video3.py, sub_v2.ass, fc_v2.txt, lw_t.json (Whisper das 6 linhas do tour), mix_v2.wav. final.mp4 intacto.
Duração 30,5 s. Áudio -14,0 LUFS (ebur128 no arquivo final), true peak -1,1 dBFS.
- Gancho igual (texto, IA 1,25x, corte seco em "decorado" 12,50 s, sem texto no topo). Plano do caído reposicionado: caído 6,02-6,90 sob "e te acertaria"; tubo 6,90-7,90 sob "Mas não é isso que acontece" (conferido em frames); homem de costas 7,90-9,10 (4 quadros repetidos pra fechar 9,10). SFX do thud/whoosh movidos pros cortes novos.
- Tour (edge-tts pt-BR-AntonioNeural +25%, pausa de 0,5 s entre frases): "Olha só esse decorado" 14,40 / "Começa pela cozinha" 15,99 / "Depois, a varanda gourmet, bem grande" 17,51 / "Aí vem a sala de estar" 20,02 / "Primeiro banheiro, primeiro quarto…" 21,72 / "e o quarto com suíte, todo planejado, bem bonito" 23,66 (termina 26,31).
- Imagem do bruto a 1x, contínua, sem congelar (src): cozinha 3,5 (12,5-17,5 s) / varanda 9,0 (17,5-20,0) / sala 13,5 (20,0-21,45) / banheiro 19,0 (21,45-22,7) / quarto 23,3 (22,7-24,15) / suíte 29,0 (24,15-26,5).
- Etiquetas (entram 0,1 s antes da palavra): COZINHA 16,47-17,5 / VARANDA GOURMET 18,09-20,0 / SALA DE ESTAR 20,5-21,45 / BANHEIRO 21,9-22,7 / QUARTO 22,7-24,15 / SUÍTE 24,22-26,3.
- CTA 26,5-30,5: card COMENTA/PERDIZES como na v1, fundo = quadro da suíte (src 30,3) congelado com zoom 5% (igual v1; congelar só no CTA). Voz IA "Comenta PERDIZES que eu te mando as condições" 26,85-29,0; 1,5 s de respiro no fim.
- Legenda: palavras do Whisper por linha (IA), tempos somados à posição de cada linha; o Whisper no áudio final confere o texto inteiro, 100% igual ao roteiro.
- Item 3 do revisor (-3 dB música/SFX em "totalmente planejado") ficou sem objeto: essa fala saiu e não há trilha.
- Pendente (Felipe): CTA com a voz IA continua; capa/título do otimizador.
Etapas (tempo real): coleta/análise do bruto ~6 min; TTS+trim+Whisper do tour ~2 min; mix+ajuste de loudness ~2 min; render ~40 s (2x, um crf17 descartado); contact+verificação ~1,5 min.
Armadilha: Whisper alucina texto em cauda silenciosa (>29,2 s) do final_v2; ignorar, não é áudio real. Python do Windows não roda scripts na pasta WSL: patch com sed/py do WSL.

## v3 (pausas 0,30 s + trilha + ding + cozinha reordenada)
Arquivos: final_v3.mp4 (25,1 MB, 1080x1920, 30 fps, crf19 maxrate 6M), contact_v3.jpg. Scripts: work/audio4.py, video4.py, patch4.py (partem de audio3/video3), plan_v3.json, mix_v3.wav. final_v2 intacto.
Duração 28,77 s (863 quadros). -14,0 LUFS (ebur128 no arquivo final), true peak -1,1 dBFS.
- Pausas entre frases do tour: 0,30 s. Voz do tour começa em 14,35 / 15,74 / 17,06 / 19,37 / 20,87 / 22,61 (termina 25,26). CTA: card em 25,27, voz 25,62-27,76, cauda 1,0 s (fim 28,77).
- Trilha: HoliznaCC0 "Windows Down" (calm, instrumental, CC0, banco do editonny visuals/library/music/calm), a partir de 8 s da faixa, -20 dB abaixo da voz (LUFS) com ducking de -3 dB com a voz presente, fade-in 0,8 s e fade-out 1,5 s. Ding (notification-ding, -12 dB) no card do CTA no lugar do pop.
- Cozinha: tanque e máquina (src 5,2) sob o fim do gancho e "Olha só esse decorado" (12,5-15,74); fogão/corredor (src 3,5-4,8) sob "Começa pela cozinha" (15,74-17,06); etiqueta COZINHA entra no corte do fogão (15,74-17,06).
- Cortes de cômodo (tl / src): varanda 17,06 / 9,0; sala 19,37 / 13,5; banheiro 20,87 / 19,0; quarto 21,85 / 23,3; suíte 23,10 / 29,0; CTA 25,27 (quadro 30,3 com zoom, como v1).
- Etiquetas: VARANDA GOURMET 17,64-19,37 / SALA DE ESTAR 19,85-20,87 / BANHEIRO 21,05-21,85 / QUARTO 21,85-22,94 / SUÍTE 23,17-25,07. Entram junto do corte e da palavra (0,1 s antes dela), não no começo seco da frase.
- Observação: no 1º quadro da suíte (23,0 s) aparece o corredor com o espelho; a etiqueta SUÍTE entra 0,17 s depois.
