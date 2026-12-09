# 4 · Revisor · Reel "bala no tubo" → Parque das Perdizes (Matheus) · 07/12/2026
Arquivo: final.mp4 (1080x1920, 30 fps, 32,9 s). Público assumido: quem procura 2 dorms em Perdizes (SP). Oferta: "comenta PERDIZES que eu te mando as condições".
Ouvido com: Whisper large-v3-turbo (final + bruto), silencedetect na trilha do corretor (work/per.wav), trechos do final re-transcritos isolados. Simulação de público = hipótese, não prova.

## Veredito: HOLD (4 itens [bloqueia])

| Peça | 5s: o que é / é pra mim / o que faço | Veredito | Motivo [bloqueia/refino] | Conserto |
|---|---|---|---|---|
| reel bala→Perdizes | "vídeo de física, bala num cano" / não sei, nada fala de casa até 12,5 s / nada, só assistir | **HOLD** | **1. [bloqueia] Teste dos 5 s:** 0–12,5 s (38% do vídeo) sem nenhum sinal de imóvel. Quem procura apê rola antes do decorado. | Sem mexer no texto aprovado: sobretítulo fixo no topo de 0 a 12,5 s (pílula do kit, Barlow, y≈330, igual às etiquetas): **"TOUR NO DECORADO · PERDIZES"**. Vira gancho duplo: "o que uma bala tem a ver com um tour?" |
| | | | **2. [bloqueia] Áudio, pausas e palavra que a legenda não mostra** (fala do Matheus): **15,4–16,2 s** pausa 0,8 s após "gourmet"; **18,6–19,4 s** pausa 0,8 s; **19,4–20,7 s** "sala, **né?** … sala de estar" (o "né?" toca e a legenda não mostra, e a palavra "sala" se repete, com 0,76 s de pausa); **23,9–25,0 s** "e…" arrastado por 1,0 s; **26,1–27,2 s** pausa 1,1 s antes de "Totalmente". | Recortes no bruto perdizes.mp4 (tempos do bruto, conferir no ouvido ±0,1 s): recorte 1 termina em **7,95** (logo após "gourmet"); recorte 3 termina em **13,0** e o 4 começa em **15,85** → "Aí a gente tem a sala de estar"; recorte 6 termina em **23,85**, o 7 começa em **26,6** → "o primeiro quarto, e o quarto com suíte"; recorte 7 termina em **27,95**, o 8 começa em **32,3**. Ganha ~4 s; refazer a legenda pelo Whisper do áudio novo. |
| | | | **3. [bloqueia] CTA na voz IA dizendo "eu te mando"** logo depois de 16 s da voz real do Matheus. O público ouve duas pessoas diferentes e o "eu" não é de ninguém. Tour também pede rosto em tela cheia no CTA, e a peça não tem rosto nenhum. | Primário: o Matheus grava uma selfie de 3 s no decorado: "Comenta PERDIZES que eu te mando as condições" → CTA de rosto (entra aqui e repõe os ~4 s cortados). Reduzido, até ele gravar: tira a voz IA do CTA e deixa o card "COMENTA PERDIZES" mudo por 2,5 s, com legenda fixa "que eu te mando as condições". |
| | | | **4. [bloqueia] Capa:** não há capa/título do `otimizador` no handoff. O 1º quadro é um cano azul sem texto, que no grid não diz nada. | Otimizador gera: still da bala de cobre na lateral do cano (≈10 s) + **"ONDE ELA PARA?"** (3 palavras, alto contraste). O vídeo responde ("no decorado"), então capa e vídeo contam a mesma história. Título de apoio: "A bala no tubo curvo foi parar num decorado em Perdizes". |
| | | | 5. [refino] **7,1–8,1 s:** o homem caído com a mancha vermelha no peito aparece enquanto a voz diz "Mas não é isso que acontece", ou seja, a imagem mostra o oposto da frase. E um homem baleado num anúncio de apê é risco de marca (e talvez de impulsionamento na Meta; hipótese, não verifiquei a política). | Cortar o plano do caído: homem de costas até 7,1 e tubo (8,1–9,1 do nagami) sob "Mas não é isso que acontece". Resolve os dois. |
| | | | 6. [refino] A voz IA do gancho funciona como narrador, mas é provisória. | Trocar pelo áudio de WhatsApp do Matheus ou pelo clone quando tiver. |
| | | | 7. [refino] **26,9–28 s:** na mixagem o Whisper ouve "também a gente planejava" (no bruto limpo ouve "totalmente planejado"). A trilha ou o SFX está brigando com a voz ali. | Música −3 dB nesse trecho; conferir no ouvido. |
| | | | 8. [refino] Decorado em 576x1024 (cara de arquivo do WhatsApp) e ampliado 1,9x: dá pra ler, mas fica macio e com borrão de movimento. | Pedir ao Matheus o arquivo original da galeria (1080p ou 4K), sem passar pelo WhatsApp. |
| | | | 9. [refino] Razão pra agir = "as condições", vaga, mas não há número confirmado. A peça responde à objeção de **produto** (tour), e está ok. | Se o Felipe confirmar 1 dado (entrada/parcela), vira etiqueta no CTA. Sem fonte, fica como está. |
| | | | 10. [refino] Encode crf19 (o quadro pede crf17) por causa do limite de 30 MB. | Ok manter se o limite é do envio; registrar a exceção. |

## Checklist
- Produto aparece: **PASS.** O decorado ocupa 12,5–32,9 s (61%), com todos os cômodos e etiqueta sincronizada com a fala.
- Texto sozinho: ok, exceto o item 5.
- Parece verdadeiro: o Matheus aparece de verdade no espelho do banheiro (27–28,5 s), o que ajuda. O CTA é o problema (item 3).
- Transição: corte seco + whoosh na palavra "decorado". Sem punch-in nem crash zoom. O zoom lento de 5% no congelado do CTA não é punch-in. A regra do match "Story → rosto" não se aplica (não é formato D).
- Técnico: acentos ok (VOCÊ, SUÍTE, CONDIÇÕES). Legenda em y≈1420 com contorno #12243a (padrão do ofício). Etiquetas em y=330, fora dos 250 px. Card do CTA no terço de cima/meio, nada cortado na borda, sem aviso, 30 fps = bruto.
- **Caso novo pro checklist (a Nicole acrescenta):** "gancho de animação 3D/trend + tour do corretor" não é Tour nem Story. Definir se exige rosto no gancho; o CTA de rosto vale igual.

## O que já funciona (manter)
O corte seco cai exatamente na palavra "decorado", e "…do Parque das Perdizes" já toca sobre a cozinha: a virada da piada acontece em cima do produto. As etiquetas dos cômodos entram junto com a fala.

---

# v2 · Revisor · final_v2.mp4 (1080x1920, 30 fps, 30,5 s) · 07/12/2026
Ouvido com: Whisper large-v3-turbo (word timestamps) no áudio do final_v2, silencedetect n=-30dB d=0.3, volumedetect nos buracos, contact sheets a 2 e 4 fps (cortesias do revisor, no temp). Simulação de público = hipótese, não prova.
Restrições do Felipe (não reabertas): (a) gancho sem texto de imóvel no topo; (b) voz IA 100%, CTA sem rosto nesta versão provisória; (c) texto do tour/CTA aprovado.

## Veredito v2: HOLD (1 item [bloqueia], conserto só de áudio, sem mexer em texto nem imagem nova)

| Peça | 5s: o que é / é pra mim / o que faço | Veredito | Motivo [bloqueia/refino] | Conserto |
|---|---|---|---|---|
| reel bala→Perdizes v2 | (com capa + título) "onde a bala para?" / "é tour de apê em Perdizes, diz o título" / "assisto até ver onde ela para" | **HOLD** | **1. [bloqueia] Pausa > 0,3 s no meio da fala, em silêncio digital (−91 dB, sem trilha nem ambiente):** 14,03–14,44 (0,41 s) · 15,47–16,03 (0,56) · 17,00–17,54 (0,54) · 19,50–20,05 (0,55) · 21,22–21,75 (0,53) · 23,15–23,70 (0,55). O gancho tem 0,22 s entre as frases e o tour tem 0,5 s: no celular, isso soa como o áudio caindo 6 vezes. | Encurtar os 6 buracos pra 0,22 s (igual ao gancho) e arrastar o corte de cômodo e a etiqueta junto com o começo de cada frase. Ganha ~1,8 s, e a peça fica em ~28,7 s. Não esticar com silêncio pra bater 30 s (ver refino 4). |
| | | | v1-2 (pausas, "né?", "sala" repetida, "e…" arrastado): **resolvido.** Sem hesitação e sem palavra sobrando. Legenda = fala, 100% (conferi palavra por palavra contra o Whisper). A cauda que o Whisper "ouve" depois de 29,0 s é alucinação dele: o trecho está em silêncio. | — |
| | | | v1-3 (troca de voz real → IA no "eu te mando"): **resolvido** dentro da restrição (b). Agora é uma voz só do começo ao fim, e o Matheus não aparece na tela (conferi o espelho da suíte 24–26,5 s e o quadro do CTA a 4 fps), então não existe voz sem dono em cima de um rosto. | Quando tiver o clone ou o áudio do Matheus, volta o CTA de rosto (fica pra v3). |
| | | | v1-4 (capa): **resolvido. PASS.** capa.png com "ONDE ELA / PARA?": 1 sujeito (a bala), 3 palavras, branco e laranja com contorno navy. Legível na miniatura 240×320 do grid 3:4. A capa pergunta, o título 1 responde "decorado do Parque das Perdizes" e o vídeo mostra isso no corte de 12,50 s: as três contam a mesma história. | — |
| | | | v1-5 (caído sob "não é isso que acontece"): **resolvido.** O caído agora está em 6,02–6,90 sob "e te acertaria" (a imagem bate com a frase) e o tubo entra sob "Mas não é isso que acontece". Continua o risco de marca/Meta de um homem baleado num anúncio de apê (hipótese, não verifiquei a política). | [refino] Se for impulsionar, trocar o caído pelo homem de costas e deixar "te acertaria" sobre a bala no tubo. |
| | | | 2. [refino] **15,9–17,5 s:** a voz diz "Começa pela cozinha" e a etiqueta COZINHA entra sobre o tanque e a máquina de lavar. O fogão e os armários aparecem antes (12,5–15,4), sob "Olha só esse decorado". Quem não conhece a planta vê uma lavanderia. | Inverter: o fogão/armário (src 3,5–5,0, repetir é permitido) entra sob "Começa pela cozinha", e o tanque/varanda fica sob "Olha só esse decorado". |
| | | | 3. [refino] Não tem trilha nenhuma: é voz IA seca, e o fim (29,0–30,5) tem 1,5 s de quadro congelado em silêncio absoluto. | Cama musical baixa (−20 dB sob a voz) no tour e no CTA, ou um ding no pop do card e a cauda cortada pra 0,8 s. |
| | | | 4. [refino] Com o item 1 consertado, a peça fica em ~28,7 s, abaixo da faixa de 30–40 s do quadro para voz IA. O texto é do Felipe e está aprovado. | Aceitar 28,7 s (encher com silêncio é pior) e avisar o Felipe na entrega. |
| | | | 5. [refino] O decorado continua 576x1024 ampliado (macio) e o encode é crf19 por causa do limite de 30 MB (os dois herdados da v1). | Pedir o arquivo original da galeria ao Matheus. |

## Checklist v2
- Produto aparece: **PASS.** O decorado ocupa 12,5–30,5 s (59%), passando por todos os cômodos, e cada etiqueta entra ~0,1 s antes da palavra.
- Texto sozinho: ok. Só o par COZINHA/tanque (refino 2).
- Parece verdadeiro: ok dentro da restrição (b). Uma voz só, sem rosto falando, sem boca fora de sincronia.
- Converte: **PASS.** Uma ação ("COMENTA PERDIZES", card e voz iguais) e uma razão ("as condições"). A peça responde à objeção de produto.
- Capa: **PASS** (acima).
- Transição: cortes secos, whoosh em "decorado" (12,50). Sem punch-in nem crash zoom. O zoom lento de 5% no CTA congelado não é punch-in. O match Story → rosto não se aplica (não é formato D).
- Técnico: acentos ok (VOCÊ, CÍRCULO, COMEÇA, SUÍTE, CONDIÇÕES). Legenda em y=1420. Etiquetas em y≈330 (borda de cima da pílula em ~268 px, fora dos 250). Card do CTA em y 395–905, nada cortado, sem aviso. −14,0 LUFS. 30 fps.

## O que já funciona (manter)
O caído saiu de baixo da frase que ele contradizia. O corte seco em "decorado" (12,50 s) continua sendo o melhor momento da peça. E a v2 tem uma voz só do começo ao fim: o público ouve um narrador, não duas pessoas.

---

# v3 · Revisor · final_v3.mp4 (1080x1920, 30 fps, 28,77 s) · 07/12/2026
Ouvido com: Whisper large-v3-turbo (word timestamps) no áudio do final_v3; silencedetect n=-30dB d=0.3 na mix final; gaps da voz medidos na trilha de voz remontada a partir de tts/ e plan_v3.json (envelope de 20 ms, limiar −35 dB); RMS da mix final nos buracos e na cauda; ebur128; frames a 4–5 fps em 5,6–7,2 / 12–14,4 / 15–17,4 / 24,8–28,77 (no temp do revisor). Simulação de público = hipótese, não prova.
Restrições do Felipe (não reabertas): gancho sem texto de imóvel no topo; voz IA 100%; texto aprovado; CTA sem rosto aceito.

## Veredito v3: PASS (nenhum [bloqueia] aberto)

| Peça | 5s: o que é / é pra mim / o que faço | Veredito | Motivo [bloqueia/refino] | Conserto |
|---|---|---|---|---|
| reel bala→Perdizes v3 | (com capa + título) "onde a bala para?" / "é tour de apê em Perdizes, diz o título" / "assisto até ver onde ela para e comento PERDIZES" | **PASS** | v2-1 (pausas em silêncio digital): **resolvido.** O silencedetect −30 dB/0,3 s não acha nenhum buraco entre 0 e 28,0 s: a trilha cobre tudo. Na voz isolada, os buracos são de 0,23–0,27 s no gancho e de 0,32–0,34 s no tour (14,03 · 15,43 · 16,76 · 19,06 · 20,57 · 22,31). Ou seja, o alvo de 0,30 s mais uns 20–40 ms de cauda do TTS, abaixo do que o ouvido percebe e com música embaixo. Tour→CTA: 0,39 s (25,26–25,64), que é a batida do card e fica preenchida pelo ding (−19 dBFS no buraco). Não é áudio caindo. | — |
| | | | Legenda = fala: **100%.** As 88 palavras do Whisper conferem palavra por palavra com o sub_v3.ass e com o texto aprovado (gancho do lines.txt + tour + CTA). Sem hesitação, sem palavra sobrando, acentos ok (VOCÊ, CÍRCULO, NÃO, É, COMEÇA, AÍ, SUÍTE, CONDIÇÕES). | — |
| | | | Voz acima da trilha: **ok.** A mix com voz fica em −12,8 dBFS RMS. A trilha sozinha, nos buracos limpos, fica entre −33 e −42 dBFS, ou seja, 20–29 dB abaixo da voz. O Whisper transcreve tudo com p ≥ 0,81. Mix final em −14,0 LUFS, true peak −1,1 dBFS. | — |
| | | | v2-2 (COZINHA sobre a lavanderia): **resolvido.** "Começa pela cozinha" (15,68) agora cai sobre armário, micro-ondas, cooktop e pia. A etiqueta COZINHA entra em 15,74. O tanque e a máquina ficam sob "Olha só esse decorado". | — |
| | | | v2-3 (sem trilha, fim congelado e mudo): **resolvido.** A trilha vai do começo ao fim, o ding toca no pop do card (25,32) e a voz termina em 27,75. A cauda tem 1,0 s com fade da música: −26 dBFS em 27,65–28,0 e menos de −43 dBFS a partir de 28,0. É um fim de fade, não um silêncio morto no meio. | — |
| | | | 1. [refino] Os buracos do tour (0,32–0,34 s) estão ~0,08 s mais longos que os do gancho (0,25 s). | Se quiser o mesmo ritmo do gancho: TGAP 0,30 → 0,24 no audio4.py. Ganha ~0,4 s. Opcional. |
| | | | 2. [refino] Os últimos ~0,75 s (28,0–28,77) ficam praticamente mudos sobre o card parado. | Cauda 1,0 → 0,6 s, ou fade da música de 1,5 → 0,8 s. Opcional: no loop do Reel isso quase não aparece. |
| | | | 3. [refino] Herdado da v2 e sem mudança: o homem caído com a mancha vermelha no peito (6,0–6,85, sob "te acertaria"). Bate com a frase, mas é risco de marca e talvez de impulsionamento na Meta (hipótese, não verifiquei a política). | Se for impulsionar, trocar pelo homem de costas e pela bala no tubo. |
| | | | 4. [refino] Herdado: 28,77 s, abaixo da faixa de 30–40 s do quadro para voz IA. O texto está aprovado e encher com silêncio seria pior. Decorado em 576x1024 ampliado. | Avisar o Felipe na entrega. Pedir o original da galeria ao Matheus. |

## Checklist v3
- Produto aparece: **PASS.** O decorado ocupa 12,50–28,77 s (57%), com o corte seco em "decorado" (12,50) e todos os cômodos com etiqueta sincronizada.
- Texto sozinho: **PASS.** O par COZINHA/imagem foi corrigido.
- Parece verdadeiro: **PASS** dentro da restrição. Uma voz só, sem rosto falando, nada fora de sincronia.
- Áudio: **PASS** (acima). Sem silêncio morto no meio, voz 20+ dB acima da trilha, −14 LUFS.
- Converte: **PASS.** Uma ação ("COMENTA PERDIZES", card e voz iguais) e uma razão ("as condições"). Responde à objeção de produto.
- Capa: **PASS.** É a mesma da v2: capa.png e otimizador.md sem alteração desde 21:10/21:11.
- Transição: cortes secos e whoosh em "decorado". Sem punch-in nem crash zoom. O zoom lento de 5% no CTA congelado não é punch-in. O match Story → rosto não se aplica (não é formato D).
- Técnico: legenda em y≈1420. Etiquetas em y≈330, fora dos 250 px. Card do CTA em y 400–900, nada cortado. "BONITO" fica 0,18 s embaixo, junto com o card (25,27–25,45), em outra faixa da tela, sem colisão. 30 fps = bruto. Sem aviso.

## O que já funciona (manter)
A trilha baixa resolveu de uma vez os buracos e o fim mudo, sem mexer em texto nem em imagem. E "Começa pela cozinha" agora mostra fogão e armário: quem não conhece a planta entende o cômodo na hora.
