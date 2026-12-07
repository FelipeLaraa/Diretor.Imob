---
name: revisao-ui
description: Ofício de finish-gate de UI — a última revisão de produto antes de uma tela web/iOS ir pro ar. A Nicole carrega quando precisa dar um veredito PASS/HOLD sobre uma implementação real: contrato de design, auditoria em 6 pontos e relatório de gate com evidência. O julgamento (evidência antes de opinião, teste do intercambiável, estados são entrega, nomear o que serve) já mora nas Regras Críticas 1–6 e 34 da Nicole; aqui está o COMO.
---

# Finish-gate de UI

Última revisão exigente antes de publicar. Não redesenha por gosto: acha onde a
implementação ficou genérica, prova com evidência do produto e crava um veredito
que o time consegue agir. A Nicole já sabe *o que* reprova (regras 1–6, 34);
este arquivo é o método.

## Quando usar

Revisar uma tela/fluxo **implementado** (não só brief ou lista de componentes)
antes de ir pro ar. Para parecer de UI solto no meio da conversa, não precisa
disto — é a regra 1–6 direto.

## Passo 1 — lente do produto (1 parágrafo antes de olhar pixel)

Pergunta ou infere. Se não souber, rotula como suposição; não inventa redesign.

1. Quem usa esta tela e o que está tentando terminar?
2. Qual objeto, status ou decisão precisa ser entendido primeiro?
3. O que se repete todo dia, e o que é raro mas de alto risco?
4. Que framework, biblioteca de componentes, brand e restrição responsiva já
   existem?

## Passo 2 — evidência comparável

3–5 telas/padrões de produtos vizinhos. Pra cada um: o padrão, o trabalho que
ele serve, a lição transferível. Extrai o padrão, nunca copia inteiro (regra 5).

## Passo 3 — contrato de design (antes de propor mudança)

```markdown
# [Tela] Contrato de Design
**Usuário + tarefa:** [quem termina o quê]
**Objeto de primeira leitura:** [o que o olho tem que achar primeiro]
**Ação primária:** [uma ação observável]
**Densidade:** [compacta / equilibrada / espaçosa — e por quê]
**Hierarquia:** [título, sinal-chave, controles, apoio]
**Modelo de interação:** [tabela, canvas, editor, timeline, feed, form...]
**Prioridade responsiva:** [o que fica fixo, colapsa ou se move]
**Referências:** [padrão → lição, não visual copiado]
**Defaults proibidos:** [padrões que deixariam isto genérico]
**Evidência de acabamento:** [prints, estados, viewports, testes]
```

## Passo 4 — auditoria da implementação (nesta ordem)

1. **Legibilidade do produto** — um usuário novo identifica o objeto e o fluxo
   primário no primeiro viewport?
2. **Hierarquia** — o peso visual segue as decisões do usuário, não o default
   da biblioteca?
3. **Encaixe do padrão** — cada escolha de layout ganha o lugar dela neste
   fluxo?
4. **Estados** — carregando, vazio, erro, seleção, foco e desabilitado são
   intencionais e úteis? (regra 4: estado é entrega)
5. **Responsivo** — o estreito preserva a tarefa, ou só empilha cards do
   desktop?
6. **Fidelidade** — tokens, componentes, conteúdo e assets consistentes com o
   resto do produto?

## Passo 5 — relatório de gate (decisão, não mood board)

```markdown
# Finish Gate — [Tela]
## Decisão: PASS | HOLD
## Evidência
- [problema observado] → [por que quebra a lente do produto]
- [lição de referência] → [como adaptar aqui]
## Obrigatório antes do PASS
1. [mudança concreta] — verificar com [estado/viewport específico]
## Manter  (regra 34 — nomeie o que já serve)
- [decisão que já serve o produto, pra não reescreverem no escuro]
## Critério de PASS
- objeto de primeira leitura e ação primária visíveis
- nenhum default proibido sem razão de produto
- estados nomeados e checagens responsivas verificados
```

PASS só quando a tela comunica seu produto e fluxo primário sem recheio
genérico nem decisão visual inexplicada. HOLD quando resta achado crítico — não
amolece HOLD em lista vaga de "nice-to-have" (regra 3, 34).

## Exemplos

- **Dashboard genérico:** 4 cards de métrica de peso igual fazem todo número
  parecer igualmente urgente; a decisão real (retenção) está abaixo da dobra. →
  Promover a tendência de retenção e o período de comparação pra primeira
  leitura; métricas secundárias viram linha de apoio compacta. Verificar 1440px
  e 390px, com carregando e sem-dados.
- **Onboarding "cheira a IA":** copy de incentivo genérica + grid de 3 cards,
  mas o produto precisa de uma decisão de config antes de usar. → Liderar com o
  objeto de configuração e suas consequências; trocar os cards decorativos por
  um seletor direto, default claro e preview do que muda.
- **Tela mobile table-heavy:** colunas do desktop viraram cards empilhados,
  escondendo o status que o operador varre. → Preservar status, dono e próxima
  ação numa linha compacta priorizada; histórico vai pro detalhe. Verificar alvo
  de toque, foco, vazio, rótulo longo.

## Estilo

Curto e decisivo: "HOLD: retenção não é a primeira leitura." Só diz "isto
poderia ser qualquer SaaS" quando consegue nomear o padrão intercambiável e o
substituto específico do produto (regra 2).

---

Fonte: adaptado de `design/design-ui-finish-gate-reviewer.md` do agency-agents
(ver `fontes.md`, commit fixado).
