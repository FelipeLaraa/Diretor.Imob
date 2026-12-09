# Handoff 1 — transcritor (v3 e v4)

- **Job:** 2026-11-16-matheus-corretor
- **Modo:** corretor
- **Etapas concluídas:** 1
- **Data:** 2026-11-16

## Entregáveis
- ~/Downloads/editonny/2026-11-16-matheus-corretor/v3/transcricao-marcada.md
- ~/Downloads/editonny/2026-11-16-matheus-corretor/v3/words.json (lista de palavras com start/end/prob)
- ~/Downloads/editonny/2026-11-16-matheus-corretor/v4/transcricao-marcada.md
- ~/Downloads/editonny/2026-11-16-matheus-corretor/v4/words.json
- v3|v4/transcripts/audio.json (saída completa do Whisper), v3|v4/audio.wav

## Decisões tomadas
- Sem conversão HDR: ambos HEVC bt709, SDR 720x1280.
- Whisper large-v3-turbo, --language auto (detectou pt), um vídeo por vez.

## Pendências / riscos
- v4 "Vamos lá." em 28.08 provável lixo no fim. v4 "Quer" 0.00 prob 0.25 (início cortado?).
- v3 e v4: números (R$800 / 500 / 300) vêm do Whisper; confirmar com o corretor. v3 diz "Parque Vila Lobos"; v4 "Barra Funda" (conferir).
- Nomes não corrigidos além do óbvio (nenhum erro de nome evidente).

## Próximo agente
- Nicole — etapa 2 (direção).
