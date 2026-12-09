# 4 · Revisor · Reel "gato 3D" → Parque das Perdizes (Matheus) · 08/12/2026
Arquivo: final.mp4 (1080x1920, 30 fps, 30,67 s, 26,5 MB). Público assumido: quem procura o primeiro imóvel / 2 dorms em Perdizes (SP). Oferta: "comenta PERDIZES que eu te mando as condições".
Ouvido com: Whisper large-v3-turbo (word timestamps) no áudio do final; silencedetect n=-30dB d=0.3; volumedetect nos buracos da voz e na cauda; ebur128. Olhado: contact sheet a cada 15 quadros (0,5 s) + folhas a 4–5 fps em 2,5–6,5 / 8,5–16,5 / 22,8–25,2 + quadro único em 15,25 (no temp do revisor). Simulação de público = hipótese, não prova.
Restrições do Felipe (não reabertas): voz IA 100%; roteiro aprovado; CTA sem rosto aceito (mesma regra da bala v3).

## Veredito: HOLD (2 itens [bloqueia])

| Peça | 5s: o que é / é pra mim / o que faço | Veredito | Motivo [bloqueia/refino] | Conserto |
|---|---|---|---|---|
| reel gato→Perdizes | "vídeo de curiosidade, gato caindo em 3D" / sem capa+título, nada diz casa até 15,2 s (igual bala, aceito pela restrição do gancho) / "assisto pra saber como ele cai" | **HOLD** | **1. [bloqueia] Capa e título não existem.** Não tem otimizador.md nem capa.png no job (a bala tinha os dois). Sem capa, o 1º quadro no grid é um gato de costas num fundo azul, e nada liga a peça a imóvel. É o que tornou a bala aprovável. | Rodar o `otimizador`: still do gato de costas no ar (~0,5 s) ou o close dos olhos (~12,3 s) + **"ONDE ELE CAI?"** (3 palavras, branco e laranja, contorno navy, igual "ONDE ELA PARA?"). Título: "O gato escolheu cair no decorado do Parque das Perdizes". Capa pergunta, título responde, e o vídeo mostra em 15,2 s. |
| | | | **2. [bloqueia] Buraco de voz no gancho, 4,56–5,62 s (1,06 s)**, depois de "no ar.". Na tela, o gato está pequeno e quase parado no plano aberto desde 3,0 s (2,7 s do mesmo quadro). É tempo morto no segundo 5, que é onde o público decide se rola. A trilha cobre o buraco (−30 dB médio, o silencedetect não acusa), mas o ouvido percebe a narração parando. Junto vem **8,80–9,50 s (0,70 s)** depois de "parte de trás.". | Cortar o vídeo do gato, não a fala (o "sem cortar" é do brief, não do Felipe): tirar ~0,75 s do plano aberto parado (src ≈4,75–5,50) e ~0,4 s entre o fim do giro e "Patas" (src ≈9,0–9,4). Puxar as falas 3–6 junto, mantendo cada uma sobre a rotação certa. Os buracos caem pra ~0,3 s. A peça fica em ~29,5 s (ver refino 5). |
| | | | 3. [refino] **13,54–15,25 s (1,7 s sem voz)** entre "onde vai cair:" e "No sofá". Aceito como batida intencional: os dois-pontos estão no texto aprovado, a câmera mergulha no sofá 3D e o whoosh+thud preenchem. Só que é longo. | Encurtar pra ~0,8 s: começar o mergulho (POV da cabeça do gato) 0,5–0,9 s antes, ou cortar 0,6 s do plano vazio de grade em 13,0–14,0. |
| | | | 4. [refino] **8,5–11,0 s:** o gato já aparece de pé, **andando** na grade, enquanto a voz diz "Patas pra baixo, olho no alvo… e ele escolhe onde vai cair". Quem vê pode ler que ele já caiu, e depois ele "cai" de novo no sofá. É do vídeo 3D de origem, não da edição. | Se o gato for re-renderizado: patas estendidas no ar, sem ciclo de caminhada. Sem re-render, ok: a frase e o mergulho final salvam o sentido. |
| | | | 5. [refino] 13,0 s: "ONDE" aparece sobre um quadro azul quase vazio (o gato sai de cena). | Opcional, junto com o refino 3. |
| | | | 6. [refino] Herdados da bala v3: 30,67 s hoje e ~29,5 s depois do item 2 (a faixa da voz IA é 30–40 s; não encher com silêncio, avisar o Felipe). Decorado em 576x1024 ampliado (macio). Encode crf19/maxrate 6M por causa do limite de 30 MB (crf17 deu 43 MB). | Avisar o Felipe na entrega. Pedir ao Matheus o original da galeria. |

## Checklist
- Produto aparece: **PASS.** O decorado ocupa 15,2–30,67 s (50%). O corte seco em 15,20 cai no sofá laranja da sala (quadro 15,25 conferido) e a voz diz "No sofá" em ~15,25. O sofá 3D vira o sofá real: a virada funciona.
- Sincronia fala × rotação: **PASS.** "Primeiro ele gira a frente do corpo" (5,62–7,20) cai sobre o giro da frente em câmera lenta. "Depois gira a parte de trás" (7,40–8,80) cai sobre o giro da traseira. "Exatamente" (12,44) cai no close dos olhos e "cair" (13,28) começa o mergulho.
- Texto sozinho: ok. Só o refino 4 (gato andando).
- Parece verdadeiro: **PASS** dentro da restrição. Uma voz só. No espelho do banheiro (23,2–23,6 s) dá pra ver o reflexo pequeno do Matheus filmando, mas ele não fala nem mexe a boca (o mesmo src da bala v3, já aprovado).
- Áudio: legenda = fala **100%** (88 palavras do Whisper × sub.ass × lines.txt, sem hesitação nem palavra sobrando). A cauda que o Whisper "ouve" em 30,0–30,6 é alucinação: o trecho está em −46,7 dB. −14,1 LUFS, true peak −1,1 dBFS, LRA 2,1. No tour, os buracos ficam entre 0,14 e 0,38 s, igual à bala v3. Problema só no gancho (item 2).
- Converte: **PASS.** Uma ação ("COMENTA PERDIZES", card e voz iguais) e uma razão ("as condições"). Responde à objeção de produto.
- Capa: **HOLD** (item 1).
- Transição: cortes secos, whoosh+thud em 15,2. Sem punch-in nem crash zoom. O zoom de 5% no CTA congelado não é punch-in. O match Story→rosto não se aplica (não é formato D).
- Técnico: acentos ok (JÁ, PÉ, NINGUÉM, TRÁS, SOFÁ, SÓ, SUÍTE, CONDIÇÕES). Legenda em y=1420. Etiquetas em y≈330, 1 por vez, entrando ~0,1 s antes da palavra (VARANDA 21,03 × 21,12; BANHEIRO 22,94 × 23,04; SUÍTE 25,06 × 25,18). Card do CTA em y 400–900, nada cortado. 30 fps = bruto. Sem aviso.

## O que já funciona (manter)
A sincronia do giro: a frente e a traseira giram exatamente nas palavras, e quem nunca viu o reflexo entende pela imagem. E o corte do sofá 3D cinza pro sofá laranja do decorado, na palavra "sofá", é a melhor virada desde a bala.

---

# 4 · Revisor · v2 / v2.1 · 08/12/2026
Arquivo: final_v2.mp4 (1080x1920, 30 fps, 28,30 s, 849 quadros, 24,7 MB). Obs.: o final.mp4 do job foi sobrescrito e hoje é idêntico ao v2; a v1 está em v1/.
Ouvido com: Whisper large-v3-turbo (word timestamps) no mix; silencedetect n=-30dB d=0.3; ebur128. Olhado: contact a cada 0,5 s, gancho a 6 fps (0–13,5 s), quadro a quadro em 139–146, 244–251, 298–305, 358–365 (cortes internos do 3D), 378–393 (corte do sofá) e 492–510 (entrada da cozinha). Capa em 240×320. Simulação de público = hipótese, não prova.

## Veredito: PASS (0 itens [bloqueia]). A duração vai como aviso pro Felipe.

| Peça | 5s: o que é / é pra mim / o que faço | Veredito | Motivo [bloqueia/refino] | Conserto |
|---|---|---|---|---|
| reel gato→Perdizes v2 | "gato 3D caindo, quero ver como ele cai" / capa "ONDE ELE CAI?" + 1ª linha "no sofá do decorado do Parque das Perdizes" põem o imóvel antes do play; no vídeo, o imóvel entra em 12,87 s / "assisto, e no fim comento PERDIZES" | **PASS** | Item 1 v1 **fechado.** A capa tem 1 sujeito (gato de costas no ar) e "ONDE ELE / CAI?" em branco e laranja com contorno navy, legível em 240×320. A capa pergunta, o título responde e o vídeo mostra. | — |
| | | | Item 2 v1 **fechado.** Pela Whisper, os buracos do gancho ficaram em 0,28 / 0,38 / 0,32 / 0,34 / 0,22 / 0,10 s. O silencedetect só acusa a cauda (27,76–28,31 s, depois do CTA). O plano aberto parado caiu de 2,7 s para 2,2 s, com voz o tempo todo. | — |
| | | | Selfie na cozinha **fechado.** Conferi os quadros 492–510 um a um: até o 500 é a sala, e do 501 (16,70 s) em diante é a cozinha. Não há quadro de selfie nem quadro misto. | — |
| | | | [refino] Pausa antes de "No sofá": 11,98 → 12,58 s pela Whisper (o editor mede 0,97 s no TTS). Tem ação na tela, porque o sofá 3D entra em 12,07 s e a câmera mergulha até 12,87 s, com whoosh e thud. É a batida dos dois-pontos do texto aprovado. | Opcional: adiantar "No sofá" ~0,3 s, de modo que "No" caia no último quadro 3D e "sofá" no sofá laranja. |
| | | | [refino] Quadro 143 (4,77 s): o corte dentro do plano aberto dá um pulinho de câmera, e o sofá 3D aparece mais perto. Lê como corte e não como erro. | Opcional: whoosh curto ou 2 quadros de fade nesse corte. |
| | | | [refino] Herdado da v1 (refino 4): "patas pra baixo" (8,35 s) entra com o gato já andando na grade. | Só com re-render do 3D. |
| | | | [aviso Felipe] 28,30 s fica abaixo da faixa de 30–40 s da voz IA. Não foi enchido com silêncio. Também segue o aviso do decorado em 576x1024 ampliado e do crf19/maxrate 6M por causa do limite de 30 MB. | Avisar o Felipe na entrega. |

## Checklist v2
- Sincronia fala × rotação: **PASS.** "Primeiro ele gira a frente do corpo" (4,84–6,36 s) cai no giro da frente, que começa em 4,83 s com o corte em "PRIMEIRO". "Depois gira a parte de trás" (6,68–8,02 s) cai no giro da traseira. "Alvo / escolhe / exatamente" cai no close dos olhos (10,07–11,4 s). "Cair" (11,65 s) cai na grade, e o sofá 3D entra em 12,07 s.
- Corte do sofá: **PASS.** Os quadros 378–385 são o mergulho no sofá 3D cinza. O 386 (12,87 s) já é o sofá laranja do decorado, e a legenda "NO" e a etiqueta SALA DE ESTAR entram juntas. "SOFÁ" (13,01 s) cai sobre o sofá real. A virada da v1 se manteve inteira.
- Cortes novos no 3D (2,25 s cortados): os quadros 248, 302 e 362 leem como troca de plano e não como salto. O 143 é refino.
- Legenda = fala: **100%.** As 88 palavras do sub.ass batem com a Whisper, sem hesitação e sem palavra sobrando. Acentos ok (JÁ, PÉ, NINGUÉM, TRÁS, SOFÁ, SÓ, SUÍTE, CONDIÇÕES).
- Áudio: −14,0 LUFS, true peak −1,1 dBFS, LRA 1,3. Os buracos do tour ficam entre 0,14 e 0,38 s, igual à v1.
- Produto: o decorado vai de 12,87 a 28,30 s (55% da peça; na v1 eram 50%).
- Converte: uma ação ("COMENTA PERDIZES", card e voz iguais) e uma razão ("as condições"). O card entra em 24,80 s e nada fica cortado.
- Capa e título: a legenda-do-post.txt é o conceito 1 do otimizador, com os créditos CC-BY e o mesmo CTA.
- Transição: só cortes secos. Sem punch-in nem crash zoom. O formato D não se aplica.

## O que já funciona (manter)
O gancho agora corre sem buraco: a fala puxa a imagem de plano em plano até o sofá. O corte do sofá 3D pro sofá laranja na palavra "sofá" continua sendo a melhor virada da série.
