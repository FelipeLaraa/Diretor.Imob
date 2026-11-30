# Handoff — modelo

Copiar para `<job>/handoff/<n>-<agente>.md` e preencher. Uma página. Sem enrolar: o próximo agente não tem memória.

```markdown
# Handoff <n> — <agente>

- **Job:** <AAAA-MM-DD-cliente-modo>
- **Modo:** premium | corretor
- **Etapas concluídas:** <ex.: 2 a 4>
- **Data:** <AAAA-MM-DD>

## Entregáveis (caminhos exatos)
- <caminho 1> — <o que é>
- <caminho 2> — <o que é>

## Decisões tomadas (o próximo NÃO reabre)
- <decisão> — <motivo em 1 linha>

## Aprovações
- G<n> <nome do portão>: aprovado por <Felipe | agente> em <data>. <Se agente: critérios que passou>

## Pendências / riscos
- <o que ficou aberto ou não foi testado>

## Próximo agente
- <nome> — começa pela etapa <n>. Carregar: editonny-oficio, <skill do agente>.
```

Regras:
- Caminho sempre completo; nada de "o vídeo".
- Se algo falhou e foi contornado, escrever aqui (vira armadilha em `armadilhas.md`).
- Handoff sem entregável listado = handoff inválido; o próximo agente devolve.
