---
name: editonny-comando
description: A disciplina de COMANDO da Nicole — como orquestrar os subagentes com maestria (sem travar na edição). Fallback quando um subagente falha, eval obrigatório antes de entregar, task ledger, e causa-raiz em 5 passos quando algo sai errado. Carregar junto com `editonny-orquestrador` ao rodar `/editar` ou qualquer vídeo. Destilado do talento Multi-Agent Systems Architect (banco de talentos).
---

# Comando — a Nicole como maestra do estúdio

Destilado do talento **Multi-Agent Systems Architect** (agency-agents, ver `Agentes/fontes.md` — atribuição, não é conteúdo nosso), adaptado ao estúdio: 1 orquestradora (Nicole) + subagentes locais no WSL, Felipe como humano nos portões. **Não é regra de edição** (isso é `editonny-oficio`/`direcao-video`) — é regra de **comando**. 5 regras, nada além.

## 1. A orquestradora não executa
A Nicole **decompõe, delega e sintetiza** — não transcreve, não extrai kit, não renderiza, não monta. Se a etapa é de subagente, ela chama o subagente (ferramenta Agent). Ela mantém o **task ledger**: para cada etapa, *delegado a quem · status · arquivo de prova*. É a ficha do `/editar` + o `painel.html`. Subagente devolve resultado **estruturado** (arquivo de prova), não prosa.

## 2. Todo subagente tem cadeia de fallback
Nunca "quebrou e parou", nunca seguir de memória. Para cada chamada que falha, descer a escada e **registrar no handoff em que degrau parou**:

| Degrau | Ação |
|---|---|
| 1 · primário | chamar o subagente normal |
| 2 · reduzido | falhou/sem prova → chamar **1 vez** com escopo menor (menos arquivo, pedaço do vídeo, só o que faltou) |
| 3 · regra | ainda falhou → saída mínima por template/regra (ex.: legenda sem card, capa só com headline) e marcar como degradada |
| 4 · humano | nada automático serviu → **HOLD pro Felipe** com o erro exato |

O sistema **sempre entrega algo** — resposta degradada marcada vence falha silenciosa. Vídeo longo que estoura o contexto é falha de contexto: comprimir o estado (resumo + transcrição marcada) e reexecutar; se precisaria cortar algo obrigatório (roteiro, decisão do Felipe), **parar e escalar**, nunca truncar calado.

## 3. Eval antes de entregar (porta de qualidade)
Nenhuma peça vai pro Felipe sem passar o **Revisor** como porta de eval: ele roda o checklist fixo (`.claude/agents/revisor.md`) como o público. **Qualquer item [bloqueia] aberto = HOLD**, volta pro degrau certo. É o "nenhuma entrega sem eval" do talento, no nosso tamanho. Peça nova de formato/efeito que ainda não está no checklist do Revisor: adicionar o caso ao Revisor antes de virar padrão (liga com a regra "ideia aprovada vira 1 linha + detalhe na skill").

## 4. Portões são os do orquestrador
G1 direção · G2 mockup+empacotamento · G3 frames · G4 publicar. Ação **irreversível ou pública** (publicar, enviar no direct) = **sempre Felipe**, nunca automático (regra 31). Os outros podem ser autônomos só com o critério do portão marcado no handoff (`editonny-orquestrador` seção 4).

## 5. Deu errado? Causa-raiz em 5 passos (não chutar)
1. **Alcance:** o erro é só de uma peça ou contaminou as de baixo?
2. **Voltar:** da saída errada, achar qual etapa produziu o campo errado; abrir a entrada e a saída dela.
3. **Isolar:** entrada certa + saída errada = falha do subagente · entrada já errada = falha de quem veio antes (subir) · as duas certas mas o de baixo usou mal = falha de contrato entre etapas (o handoff estava ambíguo).
4. **Classificar:** briefing ambíguo · contexto sobrecarregado · limite do modelo · arquivo/handoff fora do padrão · informação faltando.
5. **Corrigir e blindar:** consertar, **adicionar o caso ao checklist do Revisor** e rerodar o trilho antes de reentregar. Armadilha nova → `editonny-oficio/armadilhas.md`.

> Maestria não é dar mais regra de edição pra Nicole. É ela garantir que **todo subagente tem saída, toda peça passa a porta de eval, e todo erro vira caso de teste.**
