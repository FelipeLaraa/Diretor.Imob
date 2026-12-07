#!/bin/bash
J=$HOME/Downloads/editonny/2026-11-16-matheus-corretor
cp $J/v1/transcripts/audio.json $J/v1/words.json
cp $J/v2/transcripts/audio.json $J/v2/words.json
cat > $J/v1/transcricao-marcada.md <<'X'
# v1 — Matheus (49.4s, pt, SDR 720x1280)
Timestamp em segundos do bruto. **negrito** = vira card. ~~riscado~~ = sugestão de corte.

[0.00-2.60] Tá cansado de **pagar aluguel** de um imóvel que não é seu?
[2.99-8.88] Então fica até o final desse vídeo que eu vou te mostrar como você consegue comprar um **imóvel 100% financiado**.
[9.22-11.54] **Matheus**, eu tenho uma renda de **R$4708 mil** [?].
[11.82-12.42] Consegui comprar?
[12.60-13.28] Consegue sim.
[13.77-17.20] **Parcelinhas iniciais de apenas 350 reais** [350 com prob. baixa], tá?
[17.30-24.90] Com a **Caixa Econômica Federal**, onde você vai **financiar 100%** do seu imóvel, podendo colocar aí **até 3 pessoas** dentro do mesmo financiamento.
[25.47-26.30] ~~então é isso mesmo,~~
[26.43-34.16] aproveita essa oportunidade: **entradinha de apenas 500 reais**, o restante a **consultora** financia pra você juntamente com a Caixa, beleza?
[34.66-42.90] O apartamento são **5 cômodos**, conta com **piscina**, ~~a~~ infraestrutura completa, onde você vai estar localizado em uma das **melhores regiões de São Paulo**.
[43.78-48.88] Próximo a **Allianz Parque**, próximo ao **Metrô Barra Funda** e fácil acesso à **Marginal** também. (sem CTA falado; vídeo termina seco)

Silêncio: só 0.59s em 43.19. Sem gaguejo relevante.
Dúvidas Whisper: "R$4708 mil" (v2 diz R$4.700: provável 4.700), "350" (prob 0.33), "Allianz Parques" (certo: Parque), "Metrô" (ok).
X
cat > $J/v2/transcricao-marcada.md <<'X'
# v2 — Matheus (47.5s, pt, SDR 720x1280)
Timestamp em segundos do bruto. **negrito** = vira card. ~~riscado~~ = sugestão de corte.

[0.41-4.48] **Matheus**, eu ganho **R$4.700**, eu consigo comprar um apartamento **sem ~~do~~ [ser do] CLT**?
[4.91-6.14] Consegue sim, meu amigo.
[6.60-9.00] ~~vamos lá,~~ você só precisa ter **coragem**
[9.22-12.82] ~~então,~~ **R$15,00 [?] de entrada** você consegue tirar o seu apartamento, beleza?
[13.10-19.46] O restante, a **consultora** vai parcelar pra você aí **período de obra**, **parcelas iniciais aí de 300 reais por mês**, tá?
[19.68-23.07] E **parcela morando de apenas 1.200 reais**.
[23.46-24.13] ~~É isso mesmo tá?~~
[24.64-27.73] Matheus, eu posso colocar o meu **filho como complemento de renda**?
[27.73-31.36] A minha avó, o meu cachorro, o meu gato... ~~Também consegue, tá bom?~~ (resposta do cachorro/gato é brincadeira; corte à critério da Nicole)
[31.59-33.59] Então você consegue colocar **até 3 pessoas**, ~~tá?~~
[33.95-37.90] Pra conseguir **compor renda** com você: se você ganhar **2**, junta com mais **2**,
[37.88-41.65] consegue um apartamento aí top de **5 cômodos** com **vaga de garagem** também,
[42.53-44.81] **duas piscinas** e ainda **quadras de beach tênis**.
[45.38-47.44] **CTA**: Vai perder tempo? Não vai, né? **Então me chama** (corta no meio, sem "no WhatsApp"/contato)

Silêncios: 0.52s em 24.13, 0.56 em 41.97, 0.57 em 44.81.
Dúvidas Whisper: "R$15,00 de entrada" (provável R$1.500 ou 500, prob 0.38; checar áudio), "sem do CLT" (provável "sem ser do CLT"), "vamos" prob 0.19.
X
cat > $J/handoff/1-transcritor-v1v2.md <<'X'
# Handoff 1 — Transcritor (v1 e v2)
- Job: 2026-11-16-matheus-corretor. Modo corretor. Entrada: bruto/v1.MOV (49.3s), bruto/v2.MOV (47.5s). HEVC bt709 SDR 720x1280: sem conversão.
- Saídas: v1/ e v2/ com transcricao-marcada.md, words.json (palavra a palavra: text,start,end,prob), transcripts/audio.json, audio.wav.
- Idioma pt (auto). Engine faster-whisper large-v3-turbo. Tempo: v1 198s, v2 188s.
- Erros que ficaram (não corrigidos, só sinalizados): v1 "R$4708 mil", "350"; v2 "R$15,00 de entrada", "sem do CLT".
- Não cortei, não escolhi gancho.
X
ls -la $J/v1 $J/v2
