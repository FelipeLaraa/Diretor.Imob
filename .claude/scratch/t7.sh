J=$HOME/Downloads/editonny/2026-11-12-floyd-jaguare
START=$(cat /tmp/t0_floyd); NOW=$(date +%s); echo "gasto $(( (NOW-START)/60 )) min (conversao em diante)"
cat > $J/transcricao-marcada.md <<'MD'
# Transcrição marcada — 2026-11-12-floyd-jaguare

Corretor: Ian Gabriel (@corretorfloyd). Tema: captação Jaguaré / Vila Lobos, Minha Casa Minha Vida, Atmosfera Jaguaré.
Idioma: pt (Whisper large-v3-turbo, `--language auto`). Fala feita sobre SDR convertido (HLG -> Hable).
Legenda: **negrito** = candidato a card · ~~riscado~~ = sugestão de corte (gaguejo, repetição, pausa, erro). Só sugestão; quem decide é a Nicole.

## IMG_9395 (19,2s, 9:16) — gancho "investimento / localização"
Fonte: `/home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/sdr/IMG_9395.mp4`

- [00:00.0] ~~é~~ uma ótima opção de **investimento** para você
- [00:02.0] que procura ter uma **rentabilidade** com imóveis ~~[pausa ~0,8s antes de "ter": 02.9–03.6]~~
- [00:05.3] ~~[pausa ~1,0s: 05.8–06.6]~~ próximo aqui ao **Parque Vila Lobos**, **Marginal Pinheiro**, **Estação Vila Lobos**
- [00:10.7] tendo **fácil acesso** tanto sentido **norte** quanto sentido **sul**
- [00:15.6] ~~[pausa ~1,0s: 15.5–16.3]~~
- [00:16.3] **vem falar comigo** que eu vou te passar mais informações  (CTA)

Obs: o clipe abre no meio da frase ("é uma ótima opção...") sem dizer o que é a opção. Não nomeia o empreendimento nem fala preço.

## IMG_9398 (15,9s, 9:16) — oferta "entrada / financiamento"
Fonte: `/home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/sdr/IMG_9398.mp4`

- [00:00.4] São **apartamentos** que eu consigo te formalizar uma proposta com **R$ 800 de entrada**
- [00:04.7] E o mais bacana é que você consegue até **100% de financiamento**
- [00:08.6] dependendo da sua **renda** e da sua **simulação de financiamento com a Caixa**
- [00:13.0] **Me chame aqui** que eu vou te passar o **seu cenário**  (CTA)

Obs: Whisper escreveu "R$ 800,00"; conferir de ouvido se é 800 reais mesmo (pode ser "R$ 8.000"). "caixa" virou "Caixa" (nome próprio, correção óbvia). Sem gaguejo nem pausa relevante; clipe limpo.

## Sem fala útil (só registro)

| Arquivo | Duração | Orientação | O que aparece |
|---|---|---|---|
| IMG_9389 | 26,2s | 1920x1080 com rotação -90 (toca 9:16) | "Decorado": passeio por banheiro (box canelado, bancada de pedra, planta), cozinha/lavanderia integrada (máquina de lavar, fogão, armário suspenso com nicho iluminado), sala (sofá claro, cortina, tapete cinza/preto). Áudio praticamente mudo (-36,8 dB) |
| IMG_9399 | 2,7s | idem | Maquete, vista de cima: torre cinza com janelas acesas, entrada com marquise, jardim, lajes de lazer numeradas (14, 17, 18), rua |
| IMG_9400 | 2,2s | idem | Stand: parede de painéis com renders das áreas comuns (salão de festas com bancada amarela, espaço gourmet, sala de jogos com pebolim) |
| IMG_9401 | 2,5s | idem | Stand: parede com renders (lavanderia, mercadinho verde), vitrine em arco e torre da maquete acesa em primeiro plano |

Todos HLG (arib-std-b67), como os de fala: se entrarem na montagem, passar pelo mesmo filtro SDR. 9389/9399/9400/9401 NÃO foram convertidos.
MD
cat > $J/handoff/1-transcritor.md <<MD
# Handoff 1 — transcritor

- **Job:** 2026-11-12-floyd-jaguare
- **Modo:** corretor
- **Etapas concluídas:** 1 (SDR + inspect + transcrição do bruto)
- **Data:** 2026-11-12

## Entregáveis (caminhos exatos)
- /home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/transcricao-marcada.md — frases com timestamp, negrito e riscado
- /home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/sdr/IMG_9395.mp4 — fala do corretor, SDR (crf16), 19,2s
- /home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/sdr/IMG_9398.mp4 — fala do corretor, SDR (crf16), 15,9s
- /home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/transcricao/IMG_9395/transcripts/audio.json — Whisper com palavra a palavra
- /home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/transcricao/IMG_9398/transcripts/audio.json — idem
- /home/felipe/Downloads/editonny/2026-11-12-floyd-jaguare/bruto/ — originais HLG intactos; frames de b-roll em frames/b_*.jpg

## Decisões tomadas (o próximo NÃO reabre)
- Tonemap Hable só nos 2 clipes de fala — os demais não têm fala e ainda estão em HLG.
- Transcrição rodou por clipe (um edit-dir cada), sem workspace init: ainda não há corte para confirmar.
- Idioma pt detectado com --language auto.

## Aprovações
- Nenhuma (etapa 1 não tem portão).

## Pendências / riscos
- "R$ 800,00" no 9398: confirmar de ouvido.
- 9395 abre no meio da frase, tem 3 pausas de ~1s e não nomeia empreendimento nem preço.
- Áudio: voz ~-17 LUFS, ruído de fundo ~-46 dB (relação ~29 dB), sem eco ou chiado perceptível pelas medidas; não ouvi o áudio, eco não é medido por ffmpeg. Falta loudnorm -14 no acabamento.
- b-roll em HLG: converter SDR antes de usar.

## Próximo agente
- Nicole (etapa 2, direção). Carregar: editonny-oficio, direcao-video.
MD
ls -la $J
