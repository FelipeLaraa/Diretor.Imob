---
name: blender-3d
description: 3D SAIU do escopo da Nicole (07/12) — vai pro chat NAGAMI na nuvem; Nicole só edita vídeo
metadata:
  node_type: memory
  type: project
  originSessionId: b7b2f7da-c5fa-4ae0-96e0-ad61e0fce6b6
  modified: 2026-12-07T19:40:19.644Z
---

Em 07/12/2026 o Felipe reprovou as 2 versões da "bala no tubo curvo" em Blender local ("ficou ruim mesmo") e decidiu: **Nicole fica só com edição de vídeo; esquece o 3D.** O 3D vai rodar em nuvem no chat "NAGAMI - Desenhista e projetista 3d". O aprendizado foi passado em recado: `TUDO DE IA/recados/2026-12-07-nicole-para-nagami-3d.md`, também enviado ao NAGAMI.

O que ficou instalado no WSL, sem uso pela Nicole:
- Blender 4.5.17 em `~/.local/opt`;
- MPFB/MakeHuman, com o modelo de homem aprovado em `~/Downloads/editonny/vendor/makehuman/`.

**Why:** a GTX 1650 deixa o render lento demais pra iterar (3h22 por versão), e modelar por script não chega no realismo.
**How to apply:**
- Pedido de cena 3D → apontar pro NAGAMI, não renderizar aqui.
- Animação de vídeo segue no HyperFrames/ffmpeg ([[fx-nivel-v2-padrao]]).
