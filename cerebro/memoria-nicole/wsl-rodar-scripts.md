---
name: wsl-rodar-scripts
description: Como rodar comandos no WSL sem embaralhar (sempre via arquivo .sh)
metadata:
  node_type: memory
  type: reference
  originSessionId: b6d3f2c9-6980-4cfd-be30-a00fab1002d7
  modified: 2026-11-04T21:57:12.963Z
---

Rodar editonny/ffmpeg no WSL pelo app Windows: comando **inline** com `$VAR`, `|`, acento no path (`vídeos`) embaralha/some direto do Git Bash→wsl.exe (variável vira vazia, `mkdir ''`, "No such file").

**How to apply:** escrever um `.sh` (LF) em `.claude/scratch/`, e rodar sempre assim:
`wsl -d Ubuntu -- bash -lc 'cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch && tr -d "\r" < X.sh > /tmp/X.sh && bash /tmp/X.sh'`
O glob `TUDO*/Editony*` evita o acento. Comandos longos (render ~6min, blur ~2,5min) em segundo plano. Projeto editonny mora em `~/Downloads/editonny/...` (home WSL, não /mnt/c).
