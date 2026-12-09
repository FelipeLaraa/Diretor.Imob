
## Reel 1 · Principal (v2, editora de execucao, 12/11)
- Arquivo: /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel1-Principal.mp4 (5,97 MB, crf28, video 23,87 s / audio 23,85 s) · copia em r1/final/ · -14,6 LUFS, pico -1,6 dBFS (loudnorm TP -2,0)
- Base nova: r1/edit/fala.mp4 (22,85 s; v1 em fala_v1.mp4). Blocos: A 0-12,22 (rosto ate 4,3, depois decorado 9389 + Story) · B 12,22-19,95 (comodos do 9389 + mapa + Story) · C 19,95-22,85 CTA rosto + 1 s de respiro. Cut 716 frames.
- Pausa: silencedetect n=-30dB d=0,3 na voz do fala.mp4 novo = ZERO silencios (v1 tinha 3: 12,2 / 16,8 / 18,2).
- Legenda: Whisper rodado de novo (fala.json; v1 em fala_v1.json). 33 chunks; "no" inventado em "tanto no sentido / quanto no sentido" ignorado; "te" nao existe mais ("formalizar uma"); "marginal pinheiros" numa linha so (era 2 flashes); grafia Villa-Lobos, Marginal Pinheiros, Caixa, R$ 800.
- Re-ancorado nos tempos novos: R$ 800 contador 2,82 + moeda 3,44; "de entrada" 3,84; ate 100% 6,3/6,48; financiamento 7,42; sua renda 9,06; simulacao na Caixa 10,18; mapa entra 12,45; pinos Parque 13,06 · Marginal 14,02 · Estacao 15,00; norte 18,1; sul 19,5; CTA Me chama 20,1 · NO DIRECT 20,5 + ding · "que eu te passo" 21,1. 18 SFX re-ancorados. Story 4,3-19,97. Visual igual ao v1.
- Mapa: rotulos 42 px (eram 38), pilula Jaguare 42, norte/sul 46 (54 cortava "NORTE" na borda do painel: conferido em frame cheio 14,6 s e 19,7 s). Tudo >= 34 px.
- IMG_9399 e stands 9400/9401: fora. Nenhum nome/logo de empreendimento na tela (so o pino "Jaguare", que e o bairro).
- Contact sheet: r1/contact-grande.jpg (7x4 1fps) e r1/contact.jpg. Conferido: topo 1 card por vez, rosto livre, legenda embaixo sem erro, Story no lugar sem cobrir legenda, sem aviso.
- Defeito achado e consertado: NORTE cortado na borda do painel (54 px) -> 46 px, re-render.
- Observacao: "E" (4,22) -> "o mais" (4,76) tem 0,45 s no Whisper mas silencedetect nao acusa silencio (<0,3 s abaixo de -30 dB): e respiracao/ruido de fundo, nao pausa. Se a Nicole ouvir pausa ali, e esse ponto. "que eu" 20,84->21,22 idem.
- Tempos reais: Whisper 53 s · cut ffmpeg 21 s · compose+lint ~10 s · render HyperFrames 2 min 55 (2 renders = ~6 min) · final <1 min. Scripts: scratch/floyd/r1v2_cut.py, r1v2_scene.py, r1v2_build.sh, r1v2_render.sh, r1v2_final.sh.
- Armadilha nova: no script, `S=$(ls -d .../TUDO*/Editony*/...)` tem espaco no path: sempre "$S/arquivo" entre aspas.

## Reel 1 v3 · decorado protagonista (editora de execucao, 12/11)
- Arquivo: /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel1-Principal.mp4 (7,0 MB, crf28, 23,87 s) · -14,5 LUFS, pico -1,6 dBFS. Contact: r1/contact-grande.jpg. Scripts: scratch/floyd/r1v3_*.
- Mesmo fala.mp4, legenda (com "AO"), gancho e CTA. Fundo reescrito (IMG_9389 em velocidade normal, so ele): 4,3 porta abrindo + "ENTRA COMIGO ->" + whoosh · sala · cozinha+lavanderia · quarto · banheiro (ate 12,2) · mapa 12,4-16,05 com sala/sofa claros embaixo · 2o quarto (beliche) · cozinha (16-19,95).
- Escurecimento: gradiente so no topo (.55->0 ate 26%) e embaixo (0 ate 70%); meio 100% claro.
- Rotulos de comodo (estilo Reel 2, navy + sublinhado ouro) no meio-direita y~1190 (nao colide com cards no topo nem Story/legenda). Cards compactos no topo: ATE 100% financiado 6,3-7,8 (1,5 s) · SUA RENDA 9,06-10,5 · SIMULACAO NA CAIXA 10,18-11,7. Mapa 460 px (24% da altura) no topo. Chip "NORTE | SUL" (Barlow, setas svg) 18,12 e 19,52.
- Teste do pause: frames 4,6 / 6,5 / 8 / 10 / 13 / 16 / 19,8 s mostram o apartamento como maior parte da imagem; Story, mapa e cards ocupam so topo e canto.
- Atencao: "2o quarto" e o quarto de beliche (rotulo meu, confirmar com o Felipe se e "quarto infantil"). Render 2 min 59 s, cut 22 s.

## Reel 1 v4 (editora de execucao, 12/11, apos HOLD do revisor)
- Arquivo: Floyd-Reel1-Principal.mp4 (6,8 MB, 23,87 s, -14,6 LUFS, pico -1,5). Scripts: scratch/floyd/r1v4_*. Contact: r1/contact-grande.jpg.
- 1 mapa refeito (carrossel-mapa-03): Jaguare a esquerda, rio/Marginal diagonal no meio (com trilho), Estacao e Parque a direita; Marginal com pino no rio. Painel 460 px (24%) em y 285-745.
- 2 mapa fica de 12,4 a 20,1; setas norte/sul DENTRO do mapa (18,05/18,12 e 19,46/19,52, alinhadas ao rio); chips removidos; so 1 card por vez no topo.
- 3 janelas: huesaturation=saturation=-1:colors=b+c+m:strength=6:intensity=0.15 so no decorado (a versao -0,95 deixava azul). Cortina branca.
- 4 contadores: R$ 800 e 100% chegam ao valor em 0,2 s (6 frames); pulso/moeda em 3,05.
- 5 pino no meio/CTA em y~210 (antes 60); cards do topo desceram (ATE 100% y 290, mapa y 285).
- Nota: pino do gancho (0-4,3) segue em y150; frame ~3,0 pega o contador em R$ 799 (1 frame, ultimo antes de 800).

## Reel 2 · Tour (editora de execução)
- Arquivo: /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4 · 19,5 s · 5,3 MB (crf28) · -14,2 LUFS · pico -1,1 dBFS
- Contact sheet: <job>/r2/contact.jpg (10x3) e r2/contact-grande.jpg (7x3). Scripts: scratch/floyd/r2cut.sh, r2scene.py, r2build.sh, r2final.sh.
- Montagem: 9389 em 6 trechos (porta 1,3x, banheiro, cozinha+lavanderia, sala 2 trechos com push-in) + stand IMG_9401 (0,76x) + IMG_9400 no fim escurecido. Cena única HyperFrames sobre cut.mp4 (sem Story, sem legenda). Trilha calm-morning-coffee (acervo editonny) -22 LUFS por baixo + 9 SFX (whoosh, moeda, pop x3, whoosh+flash branco na entrada do stand, tique, ding).
- Cards (opção A): gancho carimbo ouro "R$ 800 DE ENTRADA" (contador 0→800 + moeda) + "ENTRA COMIGO →" + pino Jaguaré grande; BANHEIRO · COZINHA + LAVANDERIA · SALA (desliza da esquerda + sublinhado ouro); carimbo "LAZER COMPLETO" na entrada do stand (flash 2 frames); final R$ 800 / ME CHAMA / NO DIRECT + ding; pino grande no gancho, canto sup. esq. no meio, grande no fim.
- Desvios: (1) ajuste do cliente: IMG_9399 (maquete com placa da guarita "...Villa-Lobos") NÃO usado; stand = só 9401 e 9400 (conferi: sem nome/logo legível). (2) duração 19,5 s (stand mais curto que o plano). (3) "LAZER COMPLETO" cai sobre o stand 9401 (a maquete 9399 mostrava o lazer, mas tem a placa).
- Defeitos consertados: tail da cozinha derivava pra sala com o rótulo ainda na tela (cortei em src 14,0 e realoquei tempos); pico de áudio -0,3 dBFS no 1º final (aac estoura o TP) -> loudnorm TP -2,5 = -1,1 dBFS.
- Tempos reais: cut ~1 min · cena+build ~3 min de escrita · render HyperFrames 2 min 26 · final <1 min. Refiz cut+render 1x (ajuste do cliente + cozinha).
- Nota de olho: 1 frame de transição borrada no fim do banheiro (movimento de câmera da fonte), aceitável.

## Reel 3 · Passos (editora de execução)
- Arquivo: /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Passos.mp4 · 25,1 s (24,1 voz + 1,0 respiro) · 5,9 MB (crf28) · -14,3 LUFS · pico -1,7 dBFS
- Contact sheet: <job>/r3/contact.jpg (10x3) e r3/contact-grande.jpg (7x4). Scripts: scratch/floyd/r3cut.sh, r3scene.py, r3build.sh, r3final.sh.
- Voz IA (edge-tts Antonio) + Whisper em voz.mp4 -> words.json. Whisper trocou "Um/Dois/Três" por "1./2./3." fora do tempo: corrigi à mão pelos silêncios (6,41 / 9,99 / 14,06). Legenda 23 chunks Oswald caixa alta, 1 palavra ouro, entra 0,2s antes; "oitocentos reais" aparece "R$ 800", "cem por cento" "100%", Caixa/Villa-Lobos com grafia certa.
- Fundos: rosto.jpg escurecido (gancho) e rosto.jpg (CTA) com zoom lento; passos = 9389 em 4 trechos; local = IMG_9401 (0,76x). IMG_9399 NÃO usado (placa da guarita). Story = rosto2.jpg still, zoom 1,00→1,05, só de 3,7 a 20,5.
- Efeitos (opção A): "ALUGUEL → CHAVE" + seta ouro riscando "IMPOSSÍVEL" + tique; escada de 3 degraus azul, o pino Jaguaré sobe 1 degrau por passo (etiqueta "SIMULAÇÃO NA CAIXA" no 1, contador R$ 0→800 + moeda no degrau do 2, "ATÉ 100%" no 3); porta ouro abre com flash branco 2 frames + ding (transição especial); mini-mapa azul com 2 pinos ouro caindo ("PARQUE VILLA-LOBOS", "ESTAÇÃO") + pop x2; CTA ME CHAMA / NO DIRECT + "que eu te passo o seu cenário" + ding; pino pequeno no canto sup. esq. no fim. 14 SFX, todos abaixo da voz.
- Acréscimos meus (não estavam no criativo): etiqueta "ATÉ 100%" no passo 3 (fala dele no Reel 1) e "PERTO DE" no mapa. Se a Nicole não quiser, tirar em r3scene.py (#e3, #pt).
- Defeitos consertados: pino navy sumia sobre degraus navy e sobre o painel do mapa (degraus/painel agora azul #2F6FA8 e pino acima do painel no DOM); faixa de risco do IMPOSSÍVEL sumiu por um replace errado (opacity:0 no elemento errado); porta aparecia desde o início; pico 1ª versão.
- Tempos reais: setup+transcrição 2 min · cut 49 s · cena escrita ~15 min · render HyperFrames 4 min 37 (rodei 3x = ~14 min com os consertos) · final <1 min.
- Ideia "pino anda entre os Reels": só dentro de cada Reel (começa grande no gancho, termina no canto); não amarrei entre Reels por falta de ordem de publicação.

## Reel 3 v2 · Investidor (editora de execução) — substitui o Reel 3 Passos (voz IA, reprovado; arquivo antigo apagado)
- Arquivo: /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4 · 16,4 s · 3,6 MB (crf28) · -14,4 LUFS · pico -1,8 dBFS (loudnorm TP -2.0)
- Contact sheet: <job>/r3v2/contact-grande.jpg (11x3, 2 fps) e contact.jpg. Scripts: scratch/floyd/r3v2_*.
- Base: r3v2/edit/fala.mp4 (voz real do Floyd, rosto falando). Whisper refeito (42 palavras, 56 s). Rosto em tela cheia 0-5,2 e 12,9-16,4 (+1 s de respiro com o último frame, boca fechada, sem voz); Story = o próprio vídeo do fala.mp4 em sincronia (5,2-12,9). Nunca rosto congelado com voz.
- Decorado 9389 a 0,8x: sala c/ janela (1,9-3,0), sala TV+janela (9,0-10,7), sofá (22,0-23,3), cozinha/geladeira (24,0-26,16). Sem banheiro/quarto/cozinha do trecho do Reel 1; sem IMG_9399/9400/9401.
- Telas: gancho "INVESTIR / NO JAGUARÉ?" em 0,0 + whoosh; etiqueta ouro RENTABILIDADE em 3,86 + pop (sem número); mapa navy (painel já nasce com Jaguaré, os 3 pontos apagados e linhas fracas), pinos caem em 6,14 / 7,10 / 8,14, setas norte 11,18 / sul 12,54, rótulos 42 px; CTA "VEM FALAR / COMIGO" (−2°) + "que eu te passo mais informações" + ding em 13,4. 11 SFX, 1 por efeito.
- Legenda: 17 chunks Oswald caixa alta, Villa-Lobos/Marginal Pinheiros certos, ouro em investimento, rentabilidade, Villa-Lobos, norte, sul, comigo.
- Defeito achado e consertado: 1ª escolha de decorado caía em quarto/banheiro (os segundos do 9389 não batem com o que imaginei: 3 s quarto, 4-5 s banheiro) e abria com a mão na maçaneta; refeito olhando frames do trecho.
- Tempos: setup+Whisper ~1 min; cut ~22 s; render HyperFrames 2 min 10 (rodei 2x); final <1 min.
- Aviso: Whisper ouviu "sentido norte/sul" e "vou te passar" (o texto pedido dizia "tanto norte"/"te passo"); legenda segue o que ele disse; card do CTA segue o pedido ("te passo").

## Reel 3 v3 · Investidor (editora de execução) — v2 aprovada pelo Felipe + 2 ajustes (sem "é..." e fim em "vem falar comigo")
- Arquivo (regravado): /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4 · 14,9 s (13,37 de fala + 1,5 de respiro) · 3,3 MB (crf28) · -14,1 LUFS · pico -1,6 dBFS
- Contact sheet: <job>/r3v2/contact-grande.jpg (11x3, 2 fps). Scripts: scratch/floyd/r3v2_*.py|sh (v2 guardada em r3v2_scene_v2.bak / r3v2_cut_v2.bak).
- silencedetect n=-30dB d=0,3 na saída: só 1 silêncio, de 13,44 até o fim (o respiro); nenhuma pausa no meio da fala.
- Re-ancorado pelo Whisper novo: gancho 0-4,75 (INVESTIR/NO JAGUARÉ? 0,0; RENTABILIDADE 3,36 + pop) · local 4,75-12,45 (mapa entra 4,8 já cheio; pinos 5,58 / 6,60 / 7,56; norte 10,64; sul 12,02; Story em sincronia; mesmos 4 cômodos de decorado) · CTA 12,45 com "VEM FALAR" 12,5, COMIGO + ding em 12,92. Linha "que eu te passo mais informações" removida. 11 SFX re-ancorados. Legenda 14 chunks (última "vem falar comigo" fica até o fim).
- Conferido como público: voz real e boca mexendo em todos os quadros; 1 card por vez no topo; nada colado na borda; mapa nunca vazio; COMIGO entra junto com a palavra.
- Tempos: Whisper 40 s · cut 15 s · render 1 min 38 · final <1 min.

## Reel 3 v4 · Investidor (editora de execução) — decorado vira protagonista ("como vender o imóvel sem o imóvel?")
- Arquivo (regravado): /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4 · 14,9 s · 4,0 MB (crf28) · -14,1 LUFS · pico -1,9 dBFS · silencedetect: só o respiro final (13,44-fim)
- Contact sheet: <job>/r3v2/contact-grande.jpg (11x3, 2 fps). Scripts: scratch/floyd/r3v2_*.py|sh + r3v4_local.txt/r3v4_patch.py/r3v4_cutpatch.py (v3 em *_v3.bak).
- Corte/legenda/gancho/CTA/Story iguais. Mudanças: flash da sala (9389 9,0-9,8, tela cheia) em 3,36-4,16 sobre a etiqueta RENTABILIDADE, volta ao rosto; 4,75 corte pra mão abrindo a porta (9389 0-2 s) + "ENTRA COMIGO →" + whoosh; tour limpo e claro: porta, sala (6,75) , cozinha + lavanderia (8,65), quarto (10,85), tudo a 1,0x; rótulos de cômodo estilo Reel 2 (Barlow, y 480, sublinhado ouro, tique); mapa compacto 960x300 (23% da altura) no topo só de 5,4 a 8,2 (pinos 5,58/6,60/7,56, rótulos 36 px, já cheio); chip "↑ NORTE · SUL ↓" Barlow no topo esq. em 10,64 e 12,02. Gradiente do decorado só topo (.42) e base, meio 100% limpo (o gradiente forte original fica só nos trechos de rosto).
- Teste do público: pausado em qualquer segundo de 4,75-12,45 o que mais ocupa a tela é o apartamento (mapa só 5,4-8,2 e cobre ~23%).
- Tempos: patch+build 25 s · render 1 min 55 · final <1 min.

## Reel 3 v5 · Investidor — estáticos dentro do Reel (mapa + oferta R$ 800), 4 s a mais
- Arquivo (regravado): /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4 · 18,9 s · 4,9 MB (crf28) · -14,2 LUFS · pico -2,3 dBFS (loudnorm 2 passadas + limiter)
- Contact sheet: <job>/r3v2/contact-grande.jpg (11x4, 2 fps). Scripts: scratch/floyd/r3v2_*.py|sh (v4 em *_v4.bak) + r3v5_patch.py.
- Montagem: tour até 12,47 (igual v4) -> reel-mapa.png 12,47-14,47 (zoom 1,00→1,06) -> reel-800.png 14,47-16,47 (zoom) -> rosto do CTA (voz deslocada +4,0 s: Vem 16,5, COMIGO + ding 16,92). Transições fade de 5 frames (xfade) com whoosh em 12,47 e 14,47; moeda em 14,75 no carimbo R$ 800. SFX do CTA +4,0.
- Nos 4 s: sem legenda, sem Story, sem pino (os slides já são texto; legenda anterior encerra em 12,45), dim desligado.
- Trilha calm-morning-coffee (acervo) por baixo do vídeo TODO a ~-30 LUFS na mistura (fade in 0,6 / out 1,5) pra não ter silêncio seco nos 4 s. Desvio: o Reel não tinha trilha até a v4; ela passa a existir do início ao fim. Se o Felipe não quiser, tirar o -i do M no r3v2_final.sh (e aí os 4 s ficam só com SFX).
- Armadilha nova: loudnorm de 1 passada em mistura com 4 s só de trilha estourou o pico (+2,5 dBFS); usar 2 passadas (measured_*) + alimiter.
- Tempos: build 25 s · render 1 min 55 · final ~30 s.

## Reel 3 v6 · Investidor — resposta ao HOLD do revisor (4 s sem corretor; R$ 800 nunca falado)
- Arquivo (regravado): /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4 · 18,13 s (17,63 de fala + 0,5 de respiro) · 4,3 MB (crf28) · -14,1 LUFS · pico -2,2 dBFS (loudnorm 2 passadas + limiter)
- Contact sheet: <job>/r3v2/contact-grande.jpg (11x4, 2 fps). Scripts: scratch/floyd/r3v2_cut.py/_scene.py/_build/_render/_final + r3v6_patch.py (v5 em *_v5.bak, v4 em *_v4.bak). Whisper refeito em fala.mp4 (17,63 s).
- Silêncio: silencedetect -30dB/0,3 s na voz do cut.mp4: só 17,62-18,13 (o respiro após "comigo"). Nada de pausa no meio. Voz real em todo o Reel; áudio da fala não foi deslocado.
- Montagem: 0-9,63 igual à v4 (gancho com flash, porta, sala, cozinha; mini-mapa 5,4-8,2) -> 9,63-12,47 reel-mapa.png tela cheia (zoom 1,00→1,06, whoosh 9,63; "tanto sentido norte / quanto sentido sul") -> 12,47-16,7 reel-800.png (zoom lento, "São apartamentos... proposta com R$ 800 de entrada"; moeda em 15,48 no "800") -> CTA 16,7: VEM FALAR / COMIGO (ding 17,2) + etiqueta "NO DIRECT" logo abaixo (tique 17,55). Transições fade de 5 frames. Chips norte/sul e quarto/rm3 removidos (o slide já dá o norte-sul).
- Story em sincronia (rosto do fala.mp4, incl. 9398) de 4,77 a 16,7, também sobre os slides; legenda continua em todos os slides, sobre faixa navy (gradiente, y 1300-1920) que também cobre o rodapé "escolhe o bairro..." e o "DECORADO" do slide (ficam sob a interface).
- Pino e cartões do gancho em y>=210; mini-mapa em y 270-570; rótulos de cômodo em y 610.
- Trilha calm-morning-coffee por baixo do Reel todo (-32 LUFS na mistura, fade in 0,6 / out 1,5).
- Legenda: 20 chunks, "R$ 800" com o 800 em ouro, grafia Villa-Lobos.
- Pontos de olho: (1) o Story cobre em parte o pino "JAGUARÉ" do mapa-slide (canto inf. esq.); (2) o texto "VÁRIAS OPÇÕES NA REGIÃO" do estático foi mantido como pedido, apesar do refino do revisor (promete mais do que o Reel prova); (3) mini-mapa tem 30% da altura (270-570) por causa do y>=200 (antes 1/4).
- Tempos: Whisper 48 s · build 25 s · render 2 min 26 · final ~30 s.

## Reel 2 v2 · Tour (editora de execucao, 12/11) — conserta o HOLD do revisor
- Arquivo (regravado): /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel2-Tour.mp4 · 15,5 s · 4,7 MB (crf28) · -14,4 LUFS · pico -2,4 dBFS · v1 guardada em r2/final/Floyd-Reel2-Tour_v1.mp4
- Contact sheet: r2/contact-grande.jpg (8x4, 2 fps) e r2/contact.jpg. Scripts: scratch/floyd/r2v2_cut.sh, r2v2_scene.py, r2v2_build.sh, r2v2_final.sh (v1 intacta em r2*.sh/r2scene.py).
- [1] Cortado todo o stand (13,5-16,3 + 9400): maquete, "LAZER COMPLETO" e flash saíram. Fontes agora SO IMG_9389 + IMG_9398 (CTA). 9399/9400/9401 em lugar nenhum.
- [2] CTA = rosto em tela cheia + voz do Floyd (9398 12,85-15,75; "Me chame aqui que eu vou te passar o seu cenario"), legenda Oswald refeita do Whisper (4 chunks, y 1420, chame e cenario em ouro), card igual ao Reel 1 (ME CHAMA / NO DIRECT / que eu te passo o seu cenario) + whoosh + ding. Voz com passa-alta 90 Hz, compressor 3:1, realce 3 kHz. +12 frames de respiro (último quadro, sem voz, 0,4 s). Trilha com ducking (sidechaincompress, chave = voz) sob a voz.
- [3] Carimbo do gancho: PROPOSTA COM / R$ 800 / DE ENTRADA. Não há mais outro "R$ 800" no Reel (o final antigo saiu).
- [4] Banheiro cortado (era 4,3-5,3 do v1): fica 1,3 s. Tudo depois sobe 1,2 s; rótulos e SFX re-ancorados.
- [5] Janelas azul neon: huesaturation b+c, saturation -1, intensity 0, strength 10, lightness 1 em todo o 9389. Cortina branca (conferido em frame cheio e no contact). Atenção: não achei o "tratamento dos estáticos" em nenhum script; o filtro é meu, mesma ideia (so azul/ciano).
- [6] Pino Jaguaré em y>=200: grande y 210 no gancho, canto x40 y200 no resto. Para caber, rótulos de cômodo desceram de y230 para y290 e o carimbo/"ENTRA COMIGO" desceram (carimbo y372, entra comigo y700). Gancho "ENTRA COMIGO" com a porta mantido.
- Montagem: porta 1,3x 0-3,0 · banheiro 3,0-4,3 · cozinha+lavanderia 4,3-7,3 · sala 7,3-12,2 · CTA 12,2-15,5. 465 frames, 7 SFX (1 por efeito; whoosh/ding do CTA a -22/-20 dB, abaixo da voz).
- Defeitos achados e consertados: (a) `adelay` + `apad` no ffmpeg gerou mp4 em que a voz tocava no início e o render do HyperFrames perdeu a voz; trocado por concat de anullsrc + voz + anullsrc. (b) loudnorm de 1 e 2 passadas caiu em modo "dynamic" (LRA 12,6 > alvo) e subiu a trilha +11 dB, deixando voz e trilha quase iguais; troquei por ganho linear medido (ebur128) + alimiter 0,7. (c) pico do AAC estourava o limiter 0,84/0,8 (-1,0 / -0,5 dBFS); limiter 0,7 deixou -2,4 dBFS.
- Conferido como público (contact 2 fps): topo 1 card por vez; pino fora da faixa do cabeçalho; sem nome/logo/maquete de empreendimento; cortina branca; rosto cheio no CTA com a boca mexendo junto da voz; legenda sem erro; sem aviso na tela; CTA entra junto do "Me chame".
- Pendência de olho: ultimo meio-segundo do banheiro (src 5,0-5,3) tem leve borrão de movimento de câmera da fonte; se incomodar, cortar pra 33 frames.
- Tempos reais: Whisper do trecho 28 s · cut ffmpeg 27-46 s (2x) · compose+lint ~10 s · render HyperFrames 2 min 17 + 1 min 38 (2 renders) · final+mix <1 min (rodei 6x ate acertar o nível).
- Armadilha nova (anotada em armadilhas.md): ver abaixo.

## Reel 3 v7 · Investidor — 4 ajustes finais da revisão (só legenda + refinos)
- Arquivo regravado: /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4 · 18,13 s · 4,2 MB · -14,1 LUFS · pico -2,2 dBFS. Scripts: r3v7_patch.py (v6 em *_v6.bak).
- Legenda "TANTO NO SENTIDO NORTE" / "QUANTO NO SENTIDO SUL" (uma linha, corpo 82 px nesses 2 trechos). Mapa-slide deslocado 130 px pra direita (borda esquerda preenchida por smear): o rótulo JAGUARÉ fica fora do Story. "DECORADO": corte seco slide->rosto em 16,7 (faixa navy sai em 16,7, sem xfade). huesaturation=colors=b+c:saturation=-1:strength=10 em todo o decorado (flash e tour).
- Conferidos 3,5 / 10,5 / 11,8 / 16,57 / 16,63 / 16,7 s.

## Reel 3 v8 · Investidor — mapa-slide reduzido (substitui o deslocamento de 130 px da v7)
- Arquivo regravado: /mnt/c/Users/Felipe/Downloads/Floyd/Floyd-Reel3-Investidor.mp4 · 18,13 s · 4,1 MB · -14,1 LUFS · pico -2,2 dBFS. Scripts: r3v8_patch.py (v7 em r3v2_cut_v7.bak).
- reel-mapa.png a 82% (886x1574), alinhado à direita (margem 30 px), fundo navy 0C2237 (cor medida no slide), y0=120; zoom 1,00→1,03. Usei 82% e não 86%: com 86% o pino JAGUARÉ ficava colado na borda do Story (~232 px); com 82% fica em ~285 px, ~30 px de folga.
- Conferido 10,0 / 11,8 / 12,4 / 12,45 s: nenhum texto do slide perto da borda direita (título termina ~x 900, estação ~x 950 de 1080); JAGUARÉ fora do Story. Legenda com "no", corte seco 16,7 e decorado sem azul mantidos.
