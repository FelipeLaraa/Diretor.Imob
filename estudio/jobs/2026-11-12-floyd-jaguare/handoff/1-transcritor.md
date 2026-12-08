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
