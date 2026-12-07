---
name: face-blur-pipeline
description: DESLIGADO desde 2026-11-05 (sem blur por padrão). Pipeline de borrar rosto guardado só como referência caso o Felipe religue
metadata:
  node_type: memory
  type: project
  originSessionId: b6d3f2c9-6980-4cfd-be30-a00fab1002d7
  modified: 2026-11-04T21:57:05.022Z
---

Felipe quer o rosto **borrado/irreconhecível** nos vídeos desse estilo (vai vender). Pipeline pronto (reutilizar, não reinventar):

- **venv**: `~/.face-blur` (uv), `opencv-python-headless==4.10.0.84` + numpy. OpenCV 5 NÃO tem `CascadeClassifier` — fixar 4.10.
- **script**: `.claude/scratch/face_blur.py` — rastreia rosto (haar alt2 + profile), detecta em escala reduzida (DS=0.35, rápido ~2,5min/59s), desfoque forte barato (encolhe ~10px e amplia), máscara **oval** com borda macia, trava no último rosto se perder (nunca vaza).
- **confina na fileira do meio** da grade de 9: `TOP=H*0.42, BOT=H*0.64` — não toca cards (topo) nem legenda (base). Ver [[grade-9-quadrados]] no CLAUDE.md.
- Aplica no vídeo JÁ renderizado pelo editonny (pós-processo), com `-af loudnorm=I=-14` e `drawtext` do aviso "imagens ilustrativas" no rodapé. Arg DRAW opcional no script.
- **Gargalo que já queimou horas**: `cv2.GaussianBlur` com sigma gigante = lentíssimo. Usar resize-down/up. Nunca sigma alto.

**How to apply:** rodar `.claude/scratch/final.sh` (ajustar input e timings). Entregar sempre 2: compacto crf28 <30MB (celular) + HQ crf20 (upload).

**ATUALIZAÇÃO 2026-11-05:** Felipe mandou TIRAR o blur (custo alto; ele usa app próprio depois). Não rodar por padrão. Também obsoleto aqui: aviso "imagens ilustrativas" (sem avisos na tela) e entrega em 2 arquivos (agora 1, crf28).
