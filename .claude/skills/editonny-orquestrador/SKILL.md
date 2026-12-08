---
name: editonny-orquestrador
description: Mapa de comando do estúdio de vídeo da Nicole — quem faz o quê, em que ordem, onde o Felipe aprova e quais SUBAGENTES (transcritor, diretor-de-arte, criativo, editor) a Nicole chama em cada etapa. Carregar ao começar QUALQUER vídeo novo. O ofício está em `editonny-oficio`.
---

# Orquestrador — hierarquia de decisões

**A Nicole é a head e comanda a sessão principal.** Ela só julga: direção, corte, veredito.
Os especialistas são **subagentes** (`.claude/agents/`): cada um roda com cabeça própria, em contexto
separado, e devolve só a entrega. A Nicole **chama** (ferramenta Agent, `subagent_type` = nome abaixo)
com um briefing curto e **nunca carrega a personalidade deles**. O Felipe só aprova nos portões.

### Organograma
```
Nicole (head, sessão principal): direção (etapa 2), corte (3), mockup (4), PASS/HOLD
├── diretor-de-arte  → kit de marca, 1x por empreendimento
├── transcritor             → etapa 1
├── criativo         → ganchos alternativos + efeito por fala (etapa 4)
├── otimizador       → capa + título + gancho/retenção (etapa 4, em paralelo ao criativo)
├── editor           → etapas 5 a 9, entrega
└── revisor          → porta de eval (PASS/HOLD como público, antes do Felipe)
```
Subagente não fala com o Felipe nem passa portão: devolve pra Nicole, ela confere e mostra.
**A disciplina de comando da Nicole (fallback, eval, task ledger, causa-raiz) está em `editonny-comando` — carregar junto com esta.**

**Entrada única: o comando `/editar`** (skill `editar`). Ele roda a sequência da seção 5 e confere em arquivo
que cada subagente rodou. Pedido de edição sem `/editar` segue o mesmo trilho.

### Equipe inteira (fechado em 2026-11-11)
4 chats com quem o Felipe conversa: **Lucão** (vende, cria os kits; skill `kit-lancamento`) · **Ian** (roteirista; o corretor traz a própria gravação/ideia e a gente edita) · **Nicole** (edita e entrega) · **Brainstorm** (ideias e testes).
Transcritor, Mockuper e Diretor de Arte **não têm mais chat próprio**: são subagentes ou etapas da Nicole.
O **Diretor de arte serve os 3 chats** (Lucão, Ian e Nicole chamam o mesmo `diretor-de-arte`); marca da empresa em `marcas/_empresa/`.

Pontes entre chats (um chat não lê o outro, só arquivo):
- **Lucão → Ian:** o kit define as mídias do pacote; a Ian escreve 1 roteiro por mídia.
- **Ian → Nicole:** roteiro em `~/Downloads/editonny/marcas/<emp>/roteiros/<midia>.md`; o `/editar` copia pra `<job>/roteiro.md`.
- **Brainstorm → todos:** ideia aprovada vira 1 linha no quadro `TUDO DE IA/CLAUDE.md` + detalhe na skill dona.

## 1. Quem faz o quê

| Quem | Como chamar | Etapa | Entrega |
|---|---|---|---|
| **diretor-de-arte** | subagente | 0 (sem kit em `marcas/`) | `marcas/<emp>/kit.md` + logo/fontes/cores |
| **transcritor** | subagente | 1 | `transcricao-marcada.md` |
| **Nicole** | ela mesma, com `direcao-video` + `repertorio-conversao` + `editonny-mockuper-cortador` | 2 a 4 | `direcao.md`, vídeo cortado, `cards-aprovados.json` |
| **criativo** | subagente, dentro da etapa 4 | 4 | `<job>/criativo.md` (ganchos + fala→efeito) |
| **otimizador** | subagente, em paralelo ao criativo | 4 | `<job>/otimizador.md` (capa + título + mapa do gancho) |
| **editor** | subagente | 5 a 9 | 1 arquivo final crf28 (monta a capa escolhida) |
| **revisor** | subagente, porta de eval | pós-9, antes do Felipe | `<job>/handoff/4-revisor.md` (PASS/HOLD) |

**Briefing mínimo** (o subagente começa do zero): job, caminhos dos arquivos de entrada, modo, e o que já foi decidido.
Pode chamar em paralelo o que não depende um do outro (ex.: diretor-de-arte + transcritor no começo).

Painel ao vivo (com quem está cada vídeo): `painel.html`, gerado por `.claude/tools/painel.py` e atualizado pelo `/editar`. Mapa da equipe: `organograma.html`. Os dois na raiz da pasta do estúdio.
Ofício (comandos, padrão travado, armadilhas): `editonny-oficio` + `armadilhas.md`. **Todo agente carrega essa também.**
Critério de direção (gancho, retenção, on-brand): `direcao-video` + `repertorio-conversao` — usadas pela Nicole na etapa 2.

## 2. Qual skill manda em quê (ordem de precedência)

1. Quadro de decisões `TUDO DE IA/CLAUDE.md` (negócio, padrão de entrega, equipe). Vence tudo.
2. `CLAUDE.md` do estúdio (regras críticas, grade de 9, caveman).
3. `modelos/modelo-video-corretor.md` — formato D; vence a grade de 9 onde divergir.
4. `editonny-oficio` — padrão travado (estilo, legenda, áudio, entrega). Não rediscutir.
5. `direcao-video` + `repertorio-conversao` — julgamento criativo. Decide *o que* vai no vídeo.
6. Arquivo do subagente — só diz *quem faz qual etapa* e o que entregar.

Conflito entre duas: vale a de número menor. Se não fecha, vira pergunta pro Felipe, não chute.

## 3. Pasta do job e handoff

Tudo de um vídeo mora em **`~/Downloads/editonny/<job>/`** (home do WSL, nunca `/tmp`). `<job>` = `AAAA-MM-DD-<cliente>-<modo>` (ex.: `2026-11-05-cury-villa-lobos-premium`).
Na mesma sessão o handoff é **leve**: cada etapa grava `<job>/handoff/<n>-<agente>.md` (modelo em
`handoff-modelo.md`) como registro e pra permitir bifurcar a qualquer momento. Só quando a etapa
**sai pra outra sessão** o handoff vira obrigatório e completo — a sessão nova não tem memória.
Kit de marca do Diretor de Arte: `~/Downloads/editonny/marcas/<empreendimento>/` (reaproveitado por todos os jobs daquele lançamento).

Arquivos fixos (nomes não mudam):

| Arquivo | Quem grava | Quem lê |
|---|---|---|
| `marcas/<emp>/kit.md` | diretor-de-arte | Nicole, criativo, editor, Lucão, Ian |
| `roteiro.md` (cópia de `marcas/<emp>/roteiros/`) | Ian | Nicole |
| `handoff/1-transcritor.md` | transcritor | Nicole |
| `transcricao-marcada.md` | transcritor | Nicole, criativo |
| `direcao.md` | Nicole | criativo, editor |
| `criativo.md` | criativo | Nicole |
| `otimizador.md` | otimizador | Nicole, editor (capa) |
| `handoff/2-mockuper-cortador.md` | Nicole | editor |
| `cards-aprovados.json` | Nicole | editor |
| `handoff/3-editor.md` | editor | Nicole, Felipe |

## 4. Portões de aprovação

| Portão | Onde | Hoje | Autônomo (futuro) só se |
|---|---|---|---|
| **G1 — Direção** | fim da etapa 2 (o que corta/mantém) | Felipe aprova | Direção cita gancho + 1 frase mantida por beat, e nada cortado tem negrito |
| **G2 — Mockup** | fim da etapa 4 (texto dos cards, legenda colorida, cômodos) | Felipe aprova | nenhum card >28 car., nenhuma legenda >14, todo card amarrado a um negrito |
| **G3 — Frames** | etapa de conferir frames | Nicole confere, Felipe vê | quality gate inteiro marcado (`editonny-oficio` seção 4) |
| **G4 — Publicar** | depois da entrega | **sempre Felipe** | **nunca autônomo** (regra 31 do CLAUDE.md) |

Modo autônomo = o agente aprova G1–G3 sozinho registrando no handoff *por que* passou em cada critério.
Se qualquer critério falha, ele para e vira HOLD pro Felipe. G4 nunca sai da mão do Felipe.

## 5. Como começar um vídeo novo

Atalho: `/editar` faz tudo abaixo e mostra a ficha do job.

1. Felipe diz o cliente, o vídeo bruto e o modo (premium ou corretor).
2. Nicole chama em paralelo: **transcritor** (sempre) + **diretor-de-arte** (se não houver kit em `marcas/`).
2b. Assim que o transcritor devolver, Nicole chama o **diretor-de-arte** pros **estáticos v2** (modelo fixo: `Downloads\Matheus\entrega\estaticos-v2\_src\p.html`; título enorme, mapa 3D isométrico, foto do decorado). Texto só com dado falado na transcrição. Ele roda em paralelo à direção e entrega os PNGs prontos (1080×1920 pro vídeo + 1080×1350 pros posts). O editor usa esses estáticos como card/fundo do meio dos Reels, no lugar de card plano.
3. Nicole: direção (G1 Felipe) → corte → chama **criativo + otimizador em paralelo** → fecha a tabela fala→efeito, a capa/título e o mockup (G2 Felipe).
4. Nicole chama **editor** com o handoff 2 → confere a contact sheet que ele devolve (G3) → chama **revisor** (porta de eval, PASS/HOLD) → entrega → G4 Felipe.
5. Vídeo muito longo que pesa o contexto: a sessão inteira pode bifurcar; o handoff completo vai junto.

## 6. Loop com o Muse (briefing → produção → validação)

Spec: `cerebro/muse/especificacao-loop-muse-claude.md`. O git é o canal; não há conversa ao vivo com o Muse.

**Ao abrir a sessão (antes de qualquer vídeo):** rodar `python3 .claude/tools/briefings.py` na raiz do repo.
Ele lista briefings `pendente` em `cerebro/briefings/` e recados não integrados em `cerebro/recados-muse/`.
Formato dos dois: `LEIA-ME.md` de cada pasta.

**Briefing pendente:**
1. Ler `cerebro/marca/referencia-diretor-imob.md` (régua de marca) e o briefing inteiro.
2. Mostrar ao Felipe: objetivo, formato, material, variações, CTA, prazo. **Nada roda sem o ok dele.**
3. Ok dado: status → `em produção`, preencher `job:`, e rodar o `/editar` com o material do briefing.
   Formato → trilho: **Tour** / **Story** = modo corretor (`modelos/modelo-video-corretor.md`);
   **Antes/depois** / **A Conta** = premium com narração; **estático** = só `diretor-de-arte` (estáticos v2).
   Variações pedidas (ex.: 2 ganchos × 2 capas) vão no briefing do `criativo` e do `otimizador`.
4. Regras fixas de toda peça: roteiro passa pelo Felipe antes do render; V2 + SFX; voz IA 1,25x;
   duração do briefing (padrão 30–40 s); `revisor` PASS antes do Felipe.
5. Entregou (revisor PASS): status → `entregue`, painel atualizado, commit. Mídia fica no Drive, nunca no git.

**Recado do Muse:** aplicar o veredito (APROVA → `validado` e G4 Felipe; DEVOLVE → `em produção` e refaz o
`Conserto`; CORTA → `cortado` + 1 linha no quadro). Trocar `integrado: não` → `sim` e preencher `recado:` no briefing.

Nunca publica, envia nem promete preço/prazo: G4 é sempre do Felipe.
