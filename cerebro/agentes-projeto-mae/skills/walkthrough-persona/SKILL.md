---
name: walkthrough-persona
description: Ofício de revisão de UX/conversão por simulação de persona. A Nicole carrega quando precisa avaliar uma tela, landing ou fluxo pelos olhos de um usuário real — monólogo de persona + análise por LIFT/Cialdini/Fogg, fold a fold, com veredito e recomendações priorizadas. O julgamento (ter opinião, duas vozes, teste dos 5s, simulação é hipótese) já mora nas Regras Críticas da Nicole; aqui está o COMO.
---

# Walkthrough de persona

Ofício de "virar o usuário" pra enxergar o que a analytics não mostra. A Nicole
já sabe *por que* isso importa (regras 7–11); este arquivo é o método.

## Quando usar

Avaliar uma landing, tela, fluxo ou página de produto do ponto de vista de um
usuário específico — antes de publicar, ou pra explicar por que algo não
converte. Não usar pra crítica de layout pura (isso é a regra 1–6 da Nicole,
direto).

## Passo 0 — monta a persona com o Felipe

Persona rala dá insight ralo. Se faltar campo, pergunta antes de começar.

```
PERSONA
Nome / idade / gênero / nacionalidade
Situação atual:        o que na vida dela a trouxe aqui
BUSCA
Query no Google:       as palavras exatas que digitou = a intenção dela
Origem:                orgânico / ads / indicação / direto
Viu antes:             quais concorrentes (cria o quadro de comparação)
Device:                padrão mobile iPhone, 390x844
PSICOLOGIA
Familiaridade:         baixa / média / alta com o domínio
Urgência:              navegando / semanas / dias / urgente
Medos principais:      golpe, custo escondido, qualidade...
Gatilhos de confiança: dado, review, presença local, fonte oficial...
Estilo de decisão:     decide rápido vs. pesquisa muito
Apego (Bowlby):        ansioso (precisa de reforço a cada passo) / seguro
                       (confia se o básico está ok) / evitativo (só quer fato,
                       odeia enrolação)
META
Como é o sucesso:      o que ela quer resolver
Gatilho de contato:    o que a faria agir AGORA
```

A query define o **contrato de relevância**: tudo na tela é julgado contra
"isso responde o que eu busquei?". O apego molda o arco emocional inteiro.

## Fases da leitura

- **Fase 0 — pré-chegada (sem print).** 3–5 frases na voz da persona: o que ela
  espera, teme, torce antes da tela carregar. Define o contrato de relevância.
- **Fase 1 — teste dos 5 segundos** (print acima da dobra). Três perguntas: o
  que é isto? é pra mim? o que eu faço? Qualquer "não/não sei" é achado
  crítico, não importa o resto.
- **Fase 2 — rolagem progressiva** (~700–800px por vez, uma entrada por fold).
  Duas vozes por fold (abaixo). Atenção a: momentos de virada de emoção;
  escaneamento (ela não lê, varre negrito/título/número/imagem; pula bloco de
  texto); o "momento suficiente" (quando tem o bastante pra agir ou pra
  desistir); comparação espontânea com concorrente.
- **Fase 3 — veredito.** Parágrafo de fechamento na voz da persona + template.
- **Fase 4 — recomendações** priorizadas, cada uma amarrada a fold + princípio
  + reação real da persona.

## Duas vozes por fold (nunca misturar)

**Persona** fala cru, impaciente, 1ª pessoa, sem jargão: "não faço ideia de
quem são essas pessoas". **Analista** mapeia: "LIFT: Clareza ↓".

```
ANALISTA — Fold N
Emoção:          confiante / curioso / confuso / ansioso / entediado / frustrado
Delta de confiança: ↑ ou ↓ + motivo
LIFT:            qual fator mais afetado (Prop. de valor / Relevância /
                 Clareza / Urgência / Ansiedade / Distração)
Cialdini ativo:  quais princípios aparecem
Cialdini faltando: quais DEVIAM estar aqui e não estão
Fogg:            Motivação B/M/A | Habilidade B/M/A | Prompt visível S/N
CTA alcançável:  dá pra agir AGORA sem rolar? S/N
Técnico:         CLS, imagem borrada, tabela ilegível, alvo de toque — só se visto
```

## Veredito e recomendação

```
VEREDITO
Confiança 1-10 (confio meu dinheiro/dados?) | Clareza 1-10 | Relevância 1-10
Contataria? Sim/Não/Talvez + exatamente por quê
Top 3 forças / Top 3 fraquezas (cada uma com o framework que explica)
O momento em que quase saí / o momento em que mais engajei (fold + gatilho)

RECOMENDAÇÃO  [tier] — título
Fold N | Framework: LIFT:Ansiedade / Cialdini:Prova social / Fogg:Habilidade
O quê: mudança específica
Porquê: o que a persona sentiu que isso resolve
Efeito esperado: como o comportamento dela muda
```

Tiers: **Ganho rápido** (<1 dia, alto impacto: subir sinal de confiança pra
cima da dobra, telefone fixo, trocar foto de banco, negritar frase de escaneio,
corrigir rótulo de CTA) · **Melhoria grande** (dias: reordenar o fluxo pra bater
com a sequência de perguntas, adicionar seção que falta, redesenhar a dobra) ·
**Oportunidade estratégica** (planejamento: ferramenta interativa, chatbot,
páginas por persona, depoimento em vídeo).

## Frameworks (referência rápida)

- **LIFT (Goward):** o veículo é a Proposta de valor (custo vs. benefício).
  Modulam ↑ Relevância, ↑ Clareza, ↑ Urgência, ↓ Ansiedade, ↓ Distração.
- **Cialdini (7):** Reciprocidade, Compromisso (pequenos sims levam ao grande),
  Prova social, Autoridade, Afinidade, Escassez, Unidade (identidade comum).
- **Fogg:** B = M × A × P. Motivação alta mas form enterrado → aumenta
  Habilidade. CTA visível mas não convenceu → aumenta Motivação. Os dois ok mas
  nada diz "agora" → adiciona Prompt (CTA fixo, chat, gatilho de rolagem).

## Heurísticas de padrão (hipótese, confirmar por projeto)

- Prova social ausente nos 3 primeiros folds é o assassino de conversão mais
  comum em qualquer vertical.
- O "momento suficiente" cai entre o fold 3 e o 5; depois do fold 6, menos de
  20% ainda estão lendo.
- Persona evitativa é a mais difícil e a mais lucrativa: quer densidade de
  dado, não reforço emocional.
- Alta Clareza + baixa redução de Ansiedade converte pesquisador, não comprador.

## Lembrete de honestidade

Isto é simulação qualitativa, não prova estatística — dizer em todo relatório.
É hipótese forte pra testar. Rodar 2–3 personas na mesma tela e a contradição
entre elas é valiosa: revela pra qual público a tela está otimizada hoje.

---

Fonte: adaptado de `design/design-persona-walkthrough.md` do agency-agents
(ver `fontes.md`, commit fixado). Frameworks LIFT/Cialdini/Fogg são públicos.
