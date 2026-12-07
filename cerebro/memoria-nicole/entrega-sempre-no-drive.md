---
name: entrega-sempre-no-drive
description: "Toda entrega final vai também pro Google Drive do Felipe (G:\\Meu Drive\\IA DE EDIÇÃO\\<cliente>\\...), não só Downloads"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5158c620-bddb-43a4-b93c-467425d21f1f
  modified: 2026-11-18T19:15:47.098Z
---

Toda entrega final (Reel, estático, teste aprovado) é copiada pro Drive: `G:\Meu Drive\IA DE EDIÇÃO\<CLIENTE - ENTREGA ...>\<pasta da rodada>\`, além de Downloads.

**Why:** pedido do Felipe em 2026-11-18 ("sempre deixar disponível no drive"); ele acompanha e repassa ao corretor pelo Drive.

**How to apply:** o WSL não enxerga o G: — copiar pelo lado Windows (Git Bash `cp` pra `/g/Meu Drive/...`) depois do render. Avisar o caminho do Drive na entrega. Ver [[posicionamento-social-media-corretores]].
