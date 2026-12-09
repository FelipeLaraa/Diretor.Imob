# 4 · Revisor: pacote Floyd zona oeste (12/11/2026)

Público: inquilino de 25 a 35 anos, zona oeste de SP. Oferta: proposta com R$ 800 de entrada e até 100% financiado, conforme renda e simulação na Caixa; CTA: me chama no direct.
Revisei: Reel 1, Reel 2, carrossel-mapa 01-05, carrossel-planta 01-05, fachada, story A/B/C. O Reel 3 fica para depois.
Medi o áudio: Whisper large-v3-turbo com timestamp por palavra, silencedetect -30dB/0,3s e ebur128.
- Reel 1: maior intervalo no meio da fala = 0,24s (12,02-12,26). Sem hesitação. -14,5 LUFS.
- Reel 2: sem fala, só trilha. -14,2 LUFS.

## Veredito: HOLD no pacote (5 peças em HOLD, 3 PASS)

| Peça | 5s: o que é / é pra mim / o que faço | Veredito | Motivo [bloqueia/refino] | Conserto |
|---|---|---|---|---|
| Reel 1 Principal | "apê no Jaguaré com proposta de R$ 800 de entrada" / "se quero comprar no Jaguaré, sim (mas ninguém fala de aluguel)" / "só no fim: chamar no direct" | **HOLD** | [bloqueia] De 16,0 a 19,9s ele fala de acesso norte/sul, mas a tela mostra o 2º quarto e a cozinha. Os chips "NORTE" (18,1s) e "SUL" (19,5s) aparecem soltos sobre a geladeira e não dizem nada sozinhos. Além disso ficam 2 cards ao mesmo tempo (COZINHA + NORTE). | Manter o card do mapa na tela de 12,3 a 19,9s e desenhar as setas "sentido norte / sentido sul" ao longo da Marginal, dentro do mapa, como no carrossel-mapa-03. Apagar os chips soltos. |
| | | | [bloqueia] O mapa do Reel (12,5-16s) põe o Parque e a Estação Villa-Lobos do mesmo lado do Jaguaré, com a Marginal à direita. O carrossel-mapa, do mesmo pacote, põe os dois do outro lado do rio. Quem mora lá percebe. | Refazer o card: Jaguaré à esquerda, rio/Marginal no meio, Parque e Estação à direita (mesma geografia do carrossel-mapa-02/03). |
| | | | [refino] O gancho começa no meio da ideia ("São apartamentos...") e não chama o inquilino. | Em 0-1,4s, no lugar do chip JAGUARÉ, pôr um card no topo: "PAGA ALUGUEL NA ZONA OESTE?". Depois entra o carimbo R$ 800. |
| | | | [refino] O contador congela em "R$ 776" (3,0s) e "ATÉ 81%" (6,0s). Quem pausa lê o número errado. | Contador em até 6 frames, ou carimbo entrando já pronto. |
| | | | [refino] Janelas em azul neon (HLG) de 6 a 13s. | Aplicar o mesmo huesaturation azul/ciano usado nos estáticos. |
| | | | [refino] O chip JAGUARÉ fica em y≈60-120 durante o meio do vídeo e bate no cabeçalho "Reels". | Descer para y≥250 ou tirar no meio. |
| | | | [refino] "que eu te passo o seu cenário" é vago pra quem não conhece o termo. | No card (a legenda fica igual à fala): "QUE EU TE MOSTRO O QUE CABE NO SEU BOLSO". |
| | | | **Já funciona:** rosto no gancho com o carimbo "PROPOSTA COM R$ 800"; a condição "sua renda / simulação na Caixa" aparece honesta; o Story está sem moldura, em y 925-1305, com a legenda em y≈1420; áudio limpo. | |
| Reel 2 Tour | "tour de um apê decorado, R$ 800 de entrada" / "Jaguaré, talvez" / "só no fim: direct, mas chamar quem?" | **HOLD** | [bloqueia] De 13,5 a 16,3s aparece a maquete da torre + o stand com o carimbo "LAZER COMPLETO". É a fachada de um empreendimento específico (fere o "pulverizável"), e o Floyd nunca falou "lazer completo": fato sem fonte. | Cortar de 13,5 a 16,3s. O tour acaba na sala. |
| | | | [bloqueia] De 16,5 a 19,5s o CTA fica sobre os renders do book no stand (salão de festas, sala de jogos), sem a etiqueta SIMULAÇÃO. E não há ninguém na tela: "me chama" quem? O formato D pede rosto no CTA. | Fechar com o CTA de rosto do Reel 1 (20,08-22,56s, "Me chame aqui que eu vou te passar o seu cenário") + o mesmo card. Reaproveitar é permitido. |
| | | | [bloqueia] Carimbo "R$ 800 DE ENTRADA" sem "proposta com" e sem a condição: promete mais do que a fala dele (é o mesmo erro já corrigido no Story B). | Colocar "PROPOSTA COM" acima do carimbo, como no Reel 1. No fim, uma linha "até 100% financiado, conforme sua renda". |
| | | | [refino] De 4,3 a 5,3s o rótulo BANHEIRO fica sobre parede branca. | Cortar esse trecho. |
| | | | **Já funciona:** a mão abrindo a porta + "ENTRA COMIGO" é o melhor gancho do pacote; os rótulos de cômodo com 1 card por vez. | |
| Carrossel mapa 01-05 | "mapa da zona oeste, tem 2 dorms aqui" / "moro ou quero morar Jaguaré-Villa-Lobos: sim" / "arrasta, depois direct" | **HOLD** | [bloqueia] O 01 diz "tem 2 dorms pra você em toda essa região" e o 02 diz "várias opções na região", com 8 pinos (Leopoldina, Butantã, Rio Pequeno, Alto de Pinheiros). Ninguém confirmou que o Floyd tem estoque em cada bairro. O próprio Diretor de arte marcou isso como hipótese. | Uma pergunta do Felipe ao Floyd: "em quais bairros você tem 2 dorms?". Deixar pino só nesses. Até a resposta: "TEM 2 DORMS PERTO DO VILLA-LOBOS" e só o pino do Jaguaré. |
| | | | [refino] No 03, "PERTO DE TUDO" serve pra qualquer imóvel. | Título: "PARQUE, TREM E MARGINAL". Subtítulo: "pro norte e pro sul". |
| | | | [refino] No 05, a foto do rosto pega a boca no meio da palavra. | Trocar por um quadro de sorriso fechado. |
| | | | [refino] Linha 9-Esmeralda está certa pelo que sei (confiança alta), mas sem consulta. | Conferir no mapa da CPTM antes de publicar. |
| | | | **Já funciona:** 02/03 têm geografia legível (rio entre o Jaguaré e o parque); o 04 mostra o decorado + a oferta com condição; o rodapé "escolhe o bairro e me chama no direct". | |
| Carrossel planta (por dentro) 01-05 | "por dentro de um 2 dorms da região" / "quero ver se cabe minha vida: sim" / "arrasta, depois direct" | **HOLD** | [bloqueia] Na capa (01), o til do "REGIÃO" encosta no S de "DORMS" e lê "DORMŞ". | Aumentar a entrelinha do título (≥0,98) ou reduzir o corpo da linha 3. |
| | | | [refino] A capa (e o mapa-04, mesma foto) tem janela estourada com borda serrilhada e cadeira borrada. | Trocar por um quadro mais nítido da sala, ou suavizar só a máscara da janela. |
| | | | **Já funciona:** cada cômodo com 1 benefício que se vê na foto; o recorte "e o 2º quarto" prova os 2 dorms; a cozinha (03) é a foto mais nítida do pacote. | |
| Fachada | "apê na zona oeste, R$ 800" / "zona oeste: sim" / "direct" | **HOLD** | [bloqueia] "SEU APÊ" escrito sobre torres de maquete desenhada: não tem imóvel nenhum ("como vender o imóvel sem o imóvel?"). E a peça só repete a objeção bolso, que mapa-04, planta-05 e Story B já cobrem. | Opção 1: fundo = sala do decorado clara (o quadro de 2,0s, que está na capa do planta-01) com a etiqueta DECORADO, mantendo título, carimbo e CTA. Opção 2: cortar a peça do pacote. Recomendo a 2. |
| | | | **Já funciona:** a hierarquia título, "proposta com", carimbo, CTA. | |
| Story A enquete | "pergunta se pago aluguel" / "pago, na zona oeste: sim" / "respondo a enquete" | **PASS** | [refino] A ação é a enquete, não o direct. | Rodapé: "QUE EU TE CHAMO NO DIRECT E MOSTRO COMO TROCAR O ALUGUEL PELA PARCELA". O Floyd chama quem votar "sim". |
| | | | [refino] O sticker (y 830-1300) cobre o sofá. | Subir a foto ~150px, pra mesa e o sofá ficarem visíveis abaixo do sticker. |
| | | | **Já funciona:** o gancho fala direto com o inquilino; "troca, não soma" virou "trocar o aluguel pela parcela"; margens de 250px ok. | |
| Story B R$ 800 | "2 dorms com proposta de R$ 800" / "zona oeste: sim" / "chamo no direct" | **PASS** | [refino] A cozinha escurecida (~50%) faz o imóvel virar papel de parede. | Clarear o fundo (escurecer ~25%) só atrás do texto, com degradê. |
| | | | [refino] Rosto com a boca no meio da palavra. | Trocar por um quadro de sorriso fechado. |
| | | | **Já funciona:** oferta completa com condição + @ + CTA; nada nos 250px. | |
| Story C direct | "o Floyd me chama pro direct" / "2 dorms Jaguaré-Villa-Lobos: sim" / "chamo no direct" | **PASS** | [refino] O quadro do rosto mostra a língua (meio da palavra). | Usar um quadro de boca fechada ou sorriso. |
| | | | **Já funciona:** CTA único e grande; "especialista em Minha Casa Minha Vida" por extenso; @ legível. | |

## Pacote: 1 promessa, 1 palavra-chave, 1 destino

| Item | Situação | Conserto |
|---|---|---|
| 1 promessa | Quase. "Proposta com R$ 800 de entrada" se repete, mas o Reel 2 tira o "proposta com". | Corrigir no Reel 2 (acima). |
| 1 palavra-chave | **Falta [bloqueia].** Nenhuma peça dá a palavra pra mandar no direct, então não dá pra medir de qual peça veio o lead nem responder rápido. | Em todos os CTAs: "ME CHAMA NO DIRECT / manda **ENTRADA**". A fala do Floyd fica igual; só muda o card. |
| 1 destino | Direct em todas. O Story A é enquete: ok como ponte se o Floyd chamar no direct quem votar. | Ver o Story A. |
| Mesmo CTA | Mesmo destino, mas 3 promessas diferentes no subtítulo: "te passo o seu cenário" (Reels), "te mostro as opções que cabem no seu bolso" (estáticos), "como trocar o aluguel pela parcela" (Story A). [refino] | Unificar em "QUE EU TE MOSTRO O QUE CABE NO SEU BOLSO" (só o Story A mantém o "trocar o aluguel", porque responde à enquete). |

**Objeções cobertas:**
- **Bolso:** Reel 1, mapa-04, planta-05, Story B, fachada. Sobra peça.
- **Lugar:** Reel 1 (mapa), carrossel-mapa.
- **Produto:** Reel 2, carrossel-planta, tour do Reel 1.

**Faltam:**
- **Processo:** "como funciona? preciso de quê? minha renda dá?"
- **Confiança:** "quem é esse cara, é sério?" O "especialista em Minha Casa Minha Vida" é só uma linha, não responde.

**Risco no Reel 3:** o arquivo atual se chama "Investidor" e a fala bruta (IMG_9395) é "investimento / rentabilidade". Investidor não é o público (inquilino de 25 a 35), e seria a 2ª peça de lugar/bolso.
**Proposta pro Reel 3 refeito = processo + confiança:**
- Rosto do Floyd em 3 passos, só com o que ele já falou: "1. me chama no direct; 2. eu faço a simulação na Caixa com a sua renda; 3. te mostro a proposta com R$ 800 de entrada".
- Se ele gravar 1 frase sobre quem é ("trabalho com Minha Casa Minha Vida aqui no Jaguaré"), cobre a confiança.

## Ordem pra destravar (custo baixo para alto)
1. Planta-01: entrelinha.
2. Reel 2: cortar 13,5-16,3, trocar o CTA pelo rosto do Reel 1, colocar "proposta com".
3. Palavra-chave em todos os CTAs.
4. Reel 1: mapa com a geografia certa + setas norte/sul dentro do mapa até 19,9s.
5. Fachada: cortar.
6. Carrossel-mapa: 1 resposta do Floyd sobre os bairros.

## Reel 3 · Investidor (Revisor, 12/11) — Floyd-Reel3-Investidor.mp4 (18,9 s, v5)

Medido: Whisper large-v3-turbo (palavras), silencedetect -30dB/0,3s, RMS a cada 0,25 s, freezedetect, scene score.
Voz termina em 12,40 ("sul.") e volta em ~16,5 ("Vem falar comigo"; RMS sobe em 16,5) = **~4,1 s sem voz**. Silencedetect não acusa porque a trilha (-20 a -31 dB) preenche o buraco.

| Peça | 5s: o que é / é pra mim / o que faço | Veredito | Motivo [bloqueia/refino] | Conserto |
|---|---|---|---|---|
| Reel 3 Investidor | "Um corretor dizendo que o Jaguaré é bom pra investir" / investidor: sim; primeiro imóvel: não (é "investimento/rentabilidade", objeção = lugar) / nos 5s ainda nada; no fim, "vem falar comigo" | **HOLD** | **[bloqueia]** 12,40→16,5: 4,1 s sem o corretor (22% do Reel), no meio da fala, antes do CTA. Parece **pausa, não travamento**: a imagem se mexe (zoom 1,00→1,06, scene score > 0 em todo frame), tem trilha, whoosh e moeda. Mas pra quem assiste ele "some": a fala corre a ~3 palavras/s e cai pra zero, entram 2 cartazes lidos em silêncio. O mapa tem ~15 rótulos em 2 s (ilegível), e é aí que o dedo rola. A oferta (R$ 800), que é a razão pra agir, só aparece escrita. Ele nunca fala. | Pôr a voz real dele sob o cartaz R$ 800: IMG_9398 0,4–4,6 "...uma proposta com R$ 800 de entrada" (fato confirmado pelo Felipe), com o Story em sincronia (meio do formato D). Mapa: cortar pra ≤1,2 s como ponte (whoosh) ou pôr por cima de "norte… sul" (9,9–12,4). Meta: nenhum trecho sem voz > 0,3 s até o fim de "comigo". |
| | | | [refino] CTA final "VEM FALAR COMIGO" não diz onde. "Direct" só aparece no mapa, 4 s antes | Manter a legenda igual à fala. Abaixo do carimbo "COMIGO", pôr a etiqueta "NO DIRECT" (mesmo destino do pacote) |
| | | | [refino] "ESCOLHE O BAIRRO E ME CHAMA NO DIRECT" (y≈1600–1700) fica na faixa da legenda/@ do Reels. A etiqueta "DECORADO" (x≈870–1030, y≈1640) fica sob os ícones de curtir e comentar | Subir o CTA do mapa pra y≤1450. Levar "DECORADO" pra esquerda ou pra y≤1100 |
| | | | [refino] "VÁRIAS OPÇÕES NA REGIÃO" promete o que a imagem não prova: os pinos são genéricos e o Reel mostra 1 apê | Trocar por "DO JAGUARÉ AO VILLA-LOBOS" (já está no sobretítulo) ou tirar |
| | | | [refino] Fim: último frame congelado de 17,73 a 18,9 (1,2 s, sem voz). No loop, lê como travou | Cortar a sobra pra ≤0,4 s |
| | | | [refino] Pino "JAGUARÉ" e mini-mapa em y≈90–440: a parte de cima fica sob a interface do Reels | Começar em y≥250 |
| | | | [refino] Conferir no ouvido: o Whisper ouviu "tanto **no** sentido norte / quanto **no** sentido sul" e "rentabilidade **para** imóveis"; a legenda diz "TANTO SENTIDO NORTE" e "COM IMÓVEIS" (o Transcritor ouviu igual à legenda) | Se tiver "no", pôr na legenda |

**Já funciona:** o decorado é o protagonista (sala, cozinha + lavanderia, quarto com etiqueta por cômodo). O mini-mapa ganha um pino a cada lugar que ele fala. Voz e rosto são dele. O Story está em sincronia, sem moldura e sem contorno, à esquerda (y≈924–1304). A legenda fica em y≈1420. Não tem nome de empreendimento.

## Rodada final (Revisor, 12/11/2026)

Arquivos: /mnt/c/Users/Felipe/Downloads/Floyd/ (3 Reels + 11 estáticos). A foto do corretor no decorado (mídia 7) ficou fora.
Medi: Whisper large-v3-turbo com timestamp por palavra (vídeo inteiro e trecho isolado), silencedetect -30dB/0,3s, ebur128, freezedetect, contact sheet 2-4 fps e quadros em 1080p.
- Reel 1 (23,9 s): maior intervalo dentro da fala = 0,24 s. -14,6 LUFS. Rosto parado de 22,87 a 23,87 (1,0 s), depois do fim da fala.
- Reel 2 (15,5 s): fala só no CTA (11,9-14,8). -14,4 LUFS. A boca do CTA bate quadro a quadro com o Reel 1 (mesmo deslocamento de 7,74 s no áudio e no vídeo).
- Reel 3 (18,1 s): maior intervalo dentro da fala = 0,18 s (antes era 4,1 s). -14,1 LUFS. Nenhum quadro congelado; sobra 0,55 s no fim.

### Bloqueios da rodada anterior
| Bloqueio anterior | Situação |
|---|---|
| Reel 1: norte/sul sobre a cozinha, chips soltos | **Resolvido.** O mapa fica até 19,9 s e as setas NORTE/SUL estão dentro dele |
| Reel 1: geografia do mapa | **Resolvido.** Jaguaré à esquerda, rio no meio, Parque e Estação à direita (igual ao carrossel) |
| Reel 2: maquete/stand e "LAZER COMPLETO" | **Resolvido.** Cortado |
| Reel 2: CTA sobre render, sem pessoa | **Resolvido.** Agora o CTA é o rosto do Reel 1 |
| Reel 2: R$ 800 sem "proposta com" | **Resolvido** |
| Carrossel-mapa: bairros sem confirmação | **Fechado pelo dono** (os 8 pinos estão confirmados) |
| Planta-01: "DORMŞ" | **Resolvido.** Linhas refeitas |
| Fachada sem imóvel | **Resolvido.** O fundo é o quarto do decorado, com a etiqueta DECORADO |
| Pacote: palavra-chave | **Fechado pelo dono** ("comenta JAGUARÉ" vai no texto do post) |
| Reel 3: 4,1 s sem voz | **Resolvido.** A voz real dele ("São apartamentos... R$ 800 de entrada") entra sob o carimbo |

### Veredito: HOLD só em Reel 1 e Reel 3, por 1 legenda (custo: minutos). O resto é PASS.

| Peça | 5s: o que é / é pra mim / o que faço | Veredito | Motivo [bloqueia/refino] | Conserto |
|---|---|---|---|---|
| Reel 1 Principal | "apê com proposta de R$ 800 de entrada no Jaguaré" / "se quero comprar ali, sim" / "no fim: chamar no direct" | **HOLD** | [bloqueia] Legenda diferente da fala. Ele diz "tanto **no** sentido norte quanto **no** sentido sul" (17,44 e 19,00 s) e a legenda escreve "TANTO SENTIDO / QUANTO SENTIDO". O Whisper ouviu o "no" nas 2 passagens (vídeo inteiro e trecho isolado), e o espaço de 0,30 s entre "tanto" e "sentido" é de palavra. O Transcritor tinha ouvido sem o "no". | Ouvir 17,0-19,9 s. Se tiver o "no" (provável): legenda "TANTO NO SENTIDO NORTE / QUANTO NO SENTIDO SUL". |
| | | | [refino] 16-19,9 s: o mapa e a etiqueta "2º QUARTO"/"COZINHA" ficam juntos (2 cards) | Esconder a etiqueta do cômodo enquanto o mapa estiver na tela |
| | | | [refino] O rosto fica parado 1,0 s no fim (22,87-23,87). No loop parece que travou | Cortar em 22,9 s |
| | | | [refino] O gancho ainda não chama o inquilino | Card no topo de 0 a 1,4 s: "PAGA ALUGUEL NA ZONA OESTE?" |
| | | | [refino] O chip JAGUARÉ fica em y≈200-260, sob a interface do Reels | Descer para y≥280 |
| | | | **Já funciona:** o mapa agora conta a fala inteira (parque, Marginal, estação, setas). O carimbo "PROPOSTA COM R$ 800" sai do rosto no gancho. A condição "sua renda / simulação na Caixa" vem na hora certa. O Story não tem moldura e fica em y≈925-1305. O CTA é de rosto. | |
| Reel 2 Tour | "tour de um apê decorado, proposta com R$ 800" / "Jaguaré: sim" / "entra comigo; no fim, direct" | **PASS** | [refino] O contador do carimbo começa em "R$ 0 DE ENTRADA" (0,5 s) e passa por "R$ 478" (1,0 s). Quem pausa ou pega a capa lê uma oferta falsa | O carimbo entra já com "R$ 800" (escala + whoosh), sem contar |
| | | | [refino] "ME CHAMA" fica em y≈200-290 no CTA | Descer o bloco ~60 px |
| | | | **Já funciona:** a mão abrindo a porta + "ENTRA COMIGO" (melhor gancho do pacote). Uma etiqueta de cômodo por vez. Agora termina num rosto que fala "me chame aqui", e o card diz onde (NO DIRECT). | |
| Reel 3 Investidor | "investir no Jaguaré?" / "investidor: sim" / "no fim: falar com ele no direct" | **HOLD** | [bloqueia] É a mesma legenda do Reel 1. O Whisper ouve "tanto **no** sentido norte quanto **no** sentido sul" (10,0 e 11,5 s) e a tela mostra "TANTO SENTIDO NORTE / QUANTO SENTIDO SUL" | Mesmo conserto: "TANTO NO SENTIDO NORTE / QUANTO NO SENTIDO SUL" |
| | | | [refino] De 10,0 a 12,4 s o Story cobre o rótulo do mapa e se lê "UARÉ" | Mover o mapa ~150 px pra direita/baixo ou o rótulo JAGUARÉ pra fora da área do Story (x>280) |
| | | | [refino] Em 10-12,4 s os 25% de baixo da tela (y≈1500-1920) ficam azul-marinho vazio | Descer o mapa pra ocupar até y≈1650 |
| | | | [refino] Em 16,6 s, por cerca de 4 quadros, a faixa azul some e pisca a etiqueta "DECORADO" sob os ícones (y≈1700) antes do corte pro rosto | Cortar direto do carimbo pro rosto em 16,6 s |
| | | | [refino] Aos 3,5 s, "RENTABILIDADE" aparece 2 vezes (card + legenda) sobre um quadro borrado com a janela azul neon | Tirar o card (a legenda basta) e corrigir o azul como nos estáticos, ou manter o rosto |
| | | | **Já funciona:** o buraco de 4 s acabou. A oferta agora é falada por ele, com o Story em sincronia. A pergunta "INVESTIR NO JAGUARÉ?" filtra o público em 1 s. O CTA tem rosto + "NO DIRECT". Não sobra quadro congelado no fim. | |
| Carrossel mapa 01-05 | "mapa do Jaguaré ao Villa-Lobos, tem 2 dorms" / "moro ou quero morar ali: sim" / "arrasta, depois direct" | **PASS** | [refino] O título do 03 ("PERTO DE TUDO") serve pra qualquer imóvel. O subtítulo já salva | Inverter: título "PARQUE, TREM E MARGINAL", subtítulo "pro norte e pro sul" |
| | | | **Já funciona:** a geografia está coerente com os Reels. O 04 junta decorado + oferta + condição. O 05 tem rosto de boca fechada, @ e "Minha Casa Minha Vida" por extenso. | |
| Carrossel planta 01-05 | "por dentro de um 2 dorms da região" / "quero ver se cabe minha vida: sim" / "arrasta, depois direct" | **PASS** | sem bloqueio | |
| | | | **Já funciona:** a capa (a porta abrindo pra sala) conta o "por dentro". Cada cômodo tem 1 benefício que se vê na foto. "E o 2º quarto" prova os 2 dorms. O título está legível. | |
| Fachada (quarto) | "seu apê na zona oeste com proposta de R$ 800" / "zona oeste: sim" / "direct" | **PASS** | [refino] O nome do arquivo ("fachada") não descreve mais a peça | Renomear para "quarto-800" ao entregar |
| | | | **Já funciona:** o imóvel é o protagonista (quarto claro, etiqueta DECORADO). A hierarquia é título → oferta → CTA. | |
| Story A enquete | "pergunta se pago aluguel" / "pago na zona oeste: sim" / "respondo a enquete" | **PASS** | [refino] Não diz que o próximo passo é o direct | O Floyd chama no direct quem votar "sim" (operação, não tela) |
| | | | **Já funciona:** o sofá aparece (y 780-1000) e o sticker fica sobre a mesa. "Troca, não soma" virou "trocar o aluguel pela parcela". | |
| Story B R$ 800 | "2 dorms com proposta de R$ 800" / "zona oeste: sim" / "chamo no direct" | **PASS** | sem bloqueio | |
| | | | **Já funciona:** a cozinha e a lavanderia estão limpas no meio. Tem oferta + condição + rosto de boca fechada + @ + CTA. Nada nos 250 px. | |
| Story C direct | "o Floyd me chama pro direct" / "2 dorms Jaguaré-Villa-Lobos: sim" / "chamo no direct" | **PASS** | [refino] Sem imóvel. Só funciona como 3º story, depois do B | Publicar sempre na sequência A → B → C |
| | | | **Já funciona:** o rosto de boca fechada olha pra câmera. O CTA é único e grande. "Especialista em Minha Casa Minha Vida" responde a "quem é esse cara". | |

### Pacote
- **1 promessa:** ok. "Proposta com R$ 800 de entrada" é igual nas 14 peças.
- **1 destino:** ok, o direct.
- **Palavra-chave:** vai no texto do post (decisão do dono).
- [refino] O subtítulo do CTA ainda tem 3 versões: "te passo o seu cenário" (Reels, fala real), "opções que cabem no seu bolso" (estáticos) e "trocar o aluguel pela parcela" (Story A). Não bloqueia.

**Objeções:** cobre **bolso** (Reel 1, mapa-04, planta-05, Story B, quarto), **lugar** (Reel 1, Reel 3, carrossel-mapa), **produto** (Reel 2, carrossel-planta, quarto) e **confiança** em parte (rosto + @ + "especialista em Minha Casa Minha Vida" no mapa-05 e no Story C). **Falta processo**: "como funciona, minha renda dá?". Ninguém mostra os 3 passos (direct → simulação na Caixa com a sua renda → proposta com R$ 800). Próxima peça: um story ou um card com esses 3 passos, só com as falas que ele já gravou.

### Pra destravar
1. Ouvir 17,0-19,9 s do Reel 1 e 10,0-12,4 s do Reel 3. Se tiver o "no", pôr na legenda.
2. Re-render dos 2 Reels. O resto do pacote está aprovado pelo Revisor.
