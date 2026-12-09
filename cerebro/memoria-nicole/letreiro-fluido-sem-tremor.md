---
name: letreiro-fluido-sem-tremor
description: "Letreiro (frase do Tour, no topo desde 08/12) = entrada fluida (letra sobe do desfoque), sem chacoalho; borda do recorte suavizada no tempo"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6771c9ab-e62a-424c-8367-5b41f68aeb05
  modified: 2026-11-23T17:02:21.043Z
---

Letreiro (Floyd R2, aprovado 19/11; desde 08/12 a frase do Tour vai no TOPO, sem recorte — a borda do recorte abaixo só vale se voltar a ter recorte): cada letra sobe 46px saindo do blur 10px (expo.out 0.7s, stagger 0.03), aproximação lenta (z 50, sine) e saída subindo com blur. NUNCA chacoalho de tela/slam/giro 3D. Na montagem, alpha do person.webm com `tmix=frames=3,gblur=sigma=1.2` (para a borda não "ferver").

**Why:** Felipe: a tremedeira "parece que está brigando com o recorte"; com a versão fluida disse "entregamos o projeto perfeito".
**How to apply:** script de referência `.claude/scratch/fr2.py` (função scene + stage_final). Ver [[manter-fps-do-bruto]].
