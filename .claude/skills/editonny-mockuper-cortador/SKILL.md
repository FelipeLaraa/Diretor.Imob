---
name: editonny-mockuper-cortador
description: Etapas 2 a 4, feitas pela PRÓPRIA Nicole (não é subagente) — a Direção (gancho, ritmo, o que corta e o que mantém), o corte, a transcrição lapidada, a legenda e o mockup dos cards (no premium, também o cômodo de cada trecho). Na etapa 4 ela chama o subagente criativo pra ganchos e efeitos. Só roda depois que o subagente transcritor devolver.
---

# Mockuper + Cortador (etapas 2 a 4)

Carregar antes: `editonny-orquestrador`, `editonny-oficio`, `direcao-video` (o critério da etapa 2).
É o agente de julgamento: use o modelo mais forte. **Começa lendo** `<job>/handoff/1-transcritor.md` e `<job>/transcricao-marcada.md`.

## Etapa 2 — Direção (Nicole)
Lendo o texto bruto, decidir com `direcao-video`: gancho (primeiros 3s), ritmo/retenção, **o que corta e o que mantém**, e por quê.
Escrever em `<job>/direcao.md`: gancho escolhido, lista de cortes (com timestamp) e de trechos mantidos, 1 linha de motivo cada.
Toda contestação vem com alternativa pronta. **Portão G1:** Felipe aprova a direção antes de cortar.

## Etapa 3 — Cortar (editonny)
cut (waveform/assemble/render/verify) → align_words → captions, com `--language auto`. Sempre via `.sh`.
No premium, avisar no handoff que o **recorte da pessoa já pode começar** (depende só do corte).

## Etapa 4 — Lapidada + legenda + mockup
1. Corrigir o Whisper (`captions.py --replace "errado=certo"`), tirar alucinação ("Obrigado." no fim).
2. **Mapa de efeitos (padrão, nível V2):** a Nicole chama o subagente **criativo** (briefing: transcrição lapidada, alavanca da oferta, persona, modo, kit). Ele devolve `<job>/criativo.md` com 3–5 ganchos e 1–3 efeitos por beat. A Nicole escolhe 1 gancho e um efeito animado por beat
   (fala → objeto/gráfico, ver `editonny-oficio` seção 6) e mostra a tabela pro Felipe aprovar (G2).
   Ele só mexe se quiser trocar uma ideia ou um texto. O mockup com campos abaixo vira exceção, pra textos fixos (preço, WhatsApp/CTA):
   Mockup de **cada** card (inclusive WhatsApp/CTA), com campos editáveis: tipo, texto principal (`*asterisco*` = laranja), linha de apoio, legenda do momento, segundo de entrada.
   Avisa se o card passa de 28 caracteres ou a legenda de 14. Ver `editonny-oficio` seção 2.
3. Felipe escolhe, item a item: **card** ou **legenda colorida** (`#ff7a1a`). No premium, marca também o **cômodo de cada trecho**.
4. Nada vira card fora da lista marcada. **Portão G2:** Felipe aprova o mockup.

## Saída
- Vídeo cortado em `<job>/.../edit/` (caminho exato no handoff).
- **`<job>/cards-aprovados.json`**: lista de `{tipo, texto, apoio, at, legenda, comodo?}` (comodo só no premium).
- `<job>/handoff/2-mockuper-cortador.md` com G1 e G2 registrados (quem aprovou), decisões fechadas e pendências.
- Próximo: a Nicole chama o subagente **editor**.

## Não fazer
- Não renderizar cards nem montar nada. Isso é do Editor.
- Não reabrir decisão já aprovada em G1.
