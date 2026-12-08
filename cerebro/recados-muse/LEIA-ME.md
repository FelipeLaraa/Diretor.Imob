# Recados de validação do Muse

Veredito do Muse (CMO Reviewer) sobre uma peça entregue. Um `.md` por recado:
`AAAA-MM-DD-slug-do-briefing.md`. Escrito pelo Muse **com ok do Felipe**.

> Suposição (v1, 08/12/2026): pasta separada de `../../recados/` (raiz), que segue sendo
> recado de time/estrutura. Confirmar com o Felipe.

```
---
briefing: 2026-12-08-slug.md
veredito: APROVA | DEVOLVE | CORTA
integrado: não
---
Decisão: <uma frase>
Data: dd/mm/aaaa
Quem decidiu: Felipe
Por quê: <uma linha, com o número do teste>
Substitui: <decisão antiga, se houver>
Conserto: <só no DEVOLVE: o que mudar>
```

A Nicole aplica e troca `integrado: não` → `sim`:
- **APROVA** → briefing vira `validado`; peça segue pro Felipe (G4).
- **DEVOLVE** → briefing volta a `em produção`; refaz o `Conserto` pelo `/editar`.
- **CORTA** → briefing vira `cortado`; motivo vira 1 linha no `../quadro-de-decisoes.md`, não repete.

Decisão nova → 1 linha no quadro (troca, não soma). Só a Nicole escreve no quadro.
