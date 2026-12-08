---
name: animacao-remotion
description: Monta e renderiza shorts animados (9:16) em código com Remotion, a partir dos desenhos aprovados pela NAGAMI. Usada pela NAGAMI e pelo Editonny.
---

# Skill: animacao-remotion

Remotion = vídeo feito em React. Cada frame é código, então dá para animar
desenhos 2D com cara de anime sem software de edição. **Testado nesta máquina**
(render 1080x1920, 24 fps, 3 s): base em `ferramentas/remotion-anime/`.

## Instalar as skills oficiais do Remotion (no PC do Felipe)
```bash
npx skills add remotion-dev/skills
```
Elas ensinam o Claude a usar o Remotion (criar projeto, transições, legendas,
3D, render). Fonte: `remotion-dev/remotion`, pasta `packages/skills/skills`.

## Rodar o projeto base
```bash
cd ferramentas/remotion-anime && npm i
```
```bash
npx remotion studio
```
```bash
npx remotion render DriftTeste out/drift.mp4
```
Imagens vão em `ferramentas/remotion-anime/public/` (fora do git; o original fica no Drive).

## O que pedir ao gerador para animar bem (lição do teste)
- Cada vista/pose como **PNG separado com fundo transparente**, não o sheet
  inteiro. Recortar do sheet pega pedaço de outra vista.
- Mesma escala e mesma linha do chão em todas as poses.
- Camadas separadas quando possível: carro, rodas, fumaça, fundo.

## Linguagem anime anos 90 em código
- **Animar nos 2s/3s**: atualizar pose a cada 2–3 frames (`Math.floor(frame/2)`), não suave.
- **Speed lines** e **impact flash** (frame branco de 2–3 frames no impacto).
- **Câmera tremendo** por degraus, não contínua.
- **Pan sobre fundo pintado** (fundo maior que a tela, desliza).
- **Smear/motion blur** só em movimentos rápidos.
- Transições secas: corte, flash, wipe. Nada de dissolve longo.

## Regras de short (do Short-Video Editing Coach)
- Gancho nos 2 primeiros segundos; cada plano tem que ganhar o lugar.
- 9:16, 1080x1920; texto dentro da área segura (longe do topo e dos 25% de baixo).
- Som manda no ritmo: corte no beat; SFX de pneu, motor e impacto.
- Render final: H.264, 24 ou 30 fps.

## Quando usar Higgsfield em vez de Remotion
- Higgsfield: gerar o desenho e o movimento "orgânico" (carro derrapando de verdade).
- Remotion: montar o short: juntar clipes, texto, legenda, efeitos anime, loop, versões em lote.
