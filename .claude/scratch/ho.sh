J=~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor
cat > $J/handoff/1-transcritor.md <<'MD'
# Handoff 1 — transcritor

- **Job:** 2026-11-11-parque-das-perdizes-corretor
- **Modo:** corretor
- **Etapas concluídas:** 1 (transcrição)
- **Data:** 2026-11-11

## Entregáveis (caminhos exatos)
- ~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor/transcricao-marcada.md — 9 falas com timestamp e negrito
- ~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor/edit/words.json — 98 palavras `{w,s,e}` corrigidas, base da legenda e dos cards
- ~/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor/edit/transcripts/voz.json — saída crua do Whisper

## Decisões tomadas (o próximo NÃO reabre)
- Fonte é voz IA edge-tts Antonio (43,7 s, pt), não HDR: sem conversão SDR.
- Correções pelo roteiro: "3 a 6" -> três a seis; "AP" -> apê; "1 e 2" -> um e dois; "Palmeiras Barra Funda" fundido em "Palmeiras-Barra" + "Funda,"; "Perdizes" do CTA -> PERDIZES; "Estação" -> estação.
- Início das falas (s): F1 0.00 · F2 7.14 · F3 10.71 · F4 16.36 · F5 21.37 · F6 27.66 · F7 30.61 · F8 35.52 · F9 37.78. Fim da voz 40.16.

## Aprovações
- Nenhum portão nesta etapa.

## Pendências / riscos
- Nenhum erro do Whisper restante após a correção. Tempos são os do Whisper (palavra), não realinhados.
- Preço não aparece no áudio (correto, roteiro proíbe).
- `workspace init` não rodado: não há corte a confirmar neste job.

## Próximo agente
- Diretor de arte / Nicole — começa pela etapa 2. Carregar: editonny-oficio.
MD
ls -la $J/handoff
