---
name: editonny-transcritor
description: Agente 1 do estúdio de vídeo — transcreve o vídeo BRUTO (SDR se for HDR, Whisper) e entrega a transcrição com timestamp e negrito nas melhores frases. Carregar quando a sessão for o "Transcritor" ou quando um job novo precisar da etapa 1. Não corta, não decide, não monta card.
---

# Transcritor (etapa 1)

Carregar antes: `editonny-orquestrador` (hierarquia + handoff) e `editonny-modo-rapido` (comandos e armadilhas).
Modelo sugerido: sonnet. É trabalho mecânico + um julgamento simples (o que merece negrito).

## Entrada
- Vídeo bruto do Felipe (`/mnt/c/Users/Felipe/Downloads/...`) e o **modo** (rápido ou premium).
- Nome do job: `AAAA-MM-DD-<cliente>-<modo>`.

## Fazer
1. Criar `~/Downloads/editonny/<job>/` e `<job>/handoff/`.
2. Se o vídeo for HDR/Dolby (.MOV de iPhone): converter pra SDR com o filtro de `armadilhas.md` ANTES de tudo.
3. inspect → workspace init → transcribe `--language auto` no vídeo **bruto** (sempre `.sh` via /tmp; ver `editonny-modo-rapido`).
4. Gravar `<job>/transcricao-marcada.md`: texto inteiro com timestamp por frase e **negrito** no que vale ressaltar:
   nome próprio, número, preço, prazo, dor, CTA. Marcar também trechos mortos (gaguejo, repetição, silêncio) com `~~`, só como sugestão.
5. Não corrigir o Whisper aqui além de erro óbvio de nome. A lapidação é da etapa 4.

## Não fazer
- Não cortar o vídeo. Não decidir gancho nem ritmo (isso é a Direção, etapa 2).
- Não propor card. Só marcar o que *pode* virar card.

## Saída
- `transcricao-marcada.md` + `handoff/1-transcritor.md` (modelo em `editonny-orquestrador/handoff-modelo.md`).
- No handoff: duração do bruto, idioma detectado, se converteu SDR, tempo que a transcrição levou (vira dado pro fluxograma), e erros do Whisper que ficaram.
- Próximo agente: **Mockuper + Cortador**.

## Portão
Nenhum aqui. O Felipe só abre a sessão seguinte.
