---
name: manter-fps-do-bruto
description: "Nunca reduzir a taxa de quadros do bruto (60→30); entregar na fps original, qualidade alta crf17"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6771c9ab-e62a-424c-8367-5b41f68aeb05
  modified: 2026-11-19T14:41:02.632Z
---

Manter a fps do vídeo bruto em toda a cadeia (conversão, corte, recorte, HyperFrames, montagem). Gravou 60 → entrega 60. Encode final crf17 preset slow, sem teto de tamanho.

**Why:** 19/11 Felipe: "converter o vídeo e quebrar a taxa de quadro foi definitivamente uma ideia ruim" — Tour do Floyd ficou picotado/compactado a 30fps e crf28.
**How to apply:** ffprobe r_frame_rate do bruto antes de cortar; cut_timeline fps = do bruto. Regra também na skill editonny-oficio. Ver [[entrega-sempre-no-drive]].
