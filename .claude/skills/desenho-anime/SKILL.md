---
name: desenho-anime
description: Monta prompts de produção para desenho e animação 2D anime anos 90 (character sheet, model sheet de veículo, cena, clipe animado). Usada pela NAGAMI.
---

# Skill: desenho-anime

## 1. Bloco DNA (identidade fixa)
Preencha uma vez por personagem. Nunca muda entre variações.
```
NAME:
TYPE: (character / vehicle / prop)
SILHOUETTE: (3-5 traços que leem em 1 s)
PALETTE: (cor dominante, secundárias, acentos)
SIGNATURE DETAILS: (o que faz ser ESTE e não outro)
CONDITION / WEAR:
MOOD / PERSONALITY:
```

## 2. Estrutura do prompt (ordem importa)
1. **Sujeito + formato**: "A full character sheet / model sheet of ..."
2. **Design**: DNA em lista curta.
3. **Layout**: vistas exigidas (front, rear, left side, 3/4 hero, close-ups),
   "consistent design across all views", "clean neutral background", grid.
4. **Estilo**: "hand-drawn 2D anime, cel-shaded, 1990s anime production model
   sheet, clean ink line art, flat cel colors with one shadow tone, subtle paper
   texture".
5. **Paleta e luz**: "crisp, not oversaturated, flat even lighting".
6. **Restrições**: "vehicle only, no people, no environment".
7. **Negative** (campo separado quando o gerador aceitar):
   `3D, CGI, render, photorealistic, glossy, ray tracing, game render, depth of
   field, people, city, background scenery, inconsistent views, warped wheels,
   extra wheels, gibberish text, real brand logos, watermark`

## 3. Variações
Mudar só campos variáveis (cor, livery, rodas, pose, vista, luz). Entregar
"o que mudou" em lista antes do prompt.

## 4. Checklist pós-geração
- [ ] Parece desenhado (linha + cel), não 3D?
- [ ] Mesmo carro/personagem em todas as vistas (proporção, detalhes, decalques)?
- [ ] Vistas pedidas presentes e organizadas?
- [ ] Fundo neutro, sem cenário/pessoas?
- [ ] Rodas/mãos/olhos sem deformação? Texto sem logo real?

## 5. Prompt de animação (depois do sheet aprovado)
`[sheet como imagem de referência] + 1 ação + 1 movimento de câmera + duração
(3-8 s) + 9:16 + "2D anime, limited animation on 2s/3s, speed lines, smear
frames, 90s cel look" + negative`.

## 6. Exemplo de referência: carro de drift amarelo
Ver `personagens/drift-amarelo/` (DNA + prompt base).
