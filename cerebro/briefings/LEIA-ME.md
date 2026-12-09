# Briefings do Muse (loop Muse ↔ Claude)

Um `.md` por briefing. Nome: `AAAA-MM-DD-slug.md`. Spec: `../muse/especificacao-loop-muse-claude.md`.
Outros arquivos aqui (ex.: `tabela-efeitos-*.md`) são anexos e o leitor ignora.

## Cabeçalho obrigatório (front matter)

```
---
status: pendente
formato: Tour | A Conta | Antes/depois | Story | estático
job:
recado:
---
```

- `status`: `pendente` → `em produção` → `entregue` → `validado` (ou `devolvido` / `cortado`).
- **Muse** cria com `pendente`. **Nicole** troca o status a cada volta, preenche `job`
  (`AAAA-MM-DD-<cliente>-<modo>`) e, quando o recado chega, `recado` (caminho em `../recados-muse/`).
- Sem cabeçalho = o leitor avisa e não aciona nada.

Depois do cabeçalho vem o bloco "Pedido de criativo" (formato fixo, manual CMO §11.1).

## Ler o que está pendente

```
python3 .claude/tools/briefings.py          # pendentes + recados não integrados
python3 .claude/tools/briefings.py --todos  # tudo, com status
```
