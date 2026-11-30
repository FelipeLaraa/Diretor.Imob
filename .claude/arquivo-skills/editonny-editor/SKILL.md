---
name: editonny-editor
description: Agente 3 do estúdio de vídeo — recorte da pessoa (só premium), render rápido com cards, montagem no ffmpeg (só premium), conferir frames e acabamento/entrega. Carregar quando a sessão for o "Editor" ou nas etapas 5 a 9. Só roda depois do handoff do Mockuper + Cortador. Entrega 1 arquivo crf28.
---

# Editor (etapas 5 a 9; no rápido, 5 a 7 do fluxograma rápido)

Carregar antes: `editonny-orquestrador` e `editonny-modo-rapido` (comandos, padrão travado, armadilhas, quality gate).
**Começa lendo** `<job>/handoff/2-mockuper-cortador.md` e `<job>/cards-aprovados.json`. Se faltar entregável, devolve ao agente anterior.

## Rápido
1. **Render rápido com cards:** `cards-aprovados.json` → `project.json` (`where:top`, cards sincronizados com a fala) → `build.py compose` → `build.py hf render --quality draft`.
2. **Conferir frames:** contact sheet 1fps (`tile=10x6`); topo limpo, rosto livre, legenda ok. **Portão G3.**
3. **Acabamento e entrega:** aviso "imagens ilustrativas" + loudnorm −14 + crf28 num ffmpeg (`editonny-modo-rapido` seção 5, ainda NÃO TESTADO: se rodar, registrar o resultado lá).

## Premium (soma 2 passos)
1. **Recorte da pessoa** (`person_cutout.py`, ~3 min por min de vídeo) logo no início; conferir cabelo, mãos, bordas na amostra. Se o Cortador já disparou, só confirmar que cobre o vídeo todo.
2. **Render rápido com cards** (é a base da montagem).
3. **Montagem no ffmpeg** (`scratch/ff3.py`): fotos dos cômodos (do `comodo` de cada card) + `person.webm` em tamanho real + legenda refeita em ASS. **Não usar HyperFrames.**
4. **Conferir frames:** pessoa no meio, foto sincronizada, legenda ok. **G3.**
5. **Acabamento e entrega**, igual ao rápido.

## Saída
- 1 arquivo final (<30MB) em `~/Downloads/editonny/<job>/` e cópia em `/mnt/c/Users/Felipe/Downloads/`.
- `<job>/handoff/3-editor.md`: caminho do arquivo, G3 (quem aprovou e critérios), **tempos reais de cada etapa** (alimentam o fluxograma), armadilhas novas.
- **G4 — publicar:** nunca. Só o Felipe, com ok explícito.

## Não fazer
- Não mudar texto de card nem cômodo: isso foi aprovado em G2. Se algo não cabe, volta ao Mockuper + Cortador.
- Não religar o blur (decisão do Felipe, 2026-11-05).
