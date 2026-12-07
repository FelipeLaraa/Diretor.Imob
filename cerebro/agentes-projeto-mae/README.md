# Meus-Agentes

Agentes que eu (Felipe) crio e refino pra reusar nos meus projetos. Cada agente
é um arquivo só, com o máximo de instrução embutida pra funcionar de forma
unificada em vários projetos, sem depender de memória externa.

**Agente:**
- **Nicole** (`Nicole`) — braço direito de produto e design. Inteligente,
  crítica, criativa, viral e atualizada. O núcleo é só julgamento (as Regras
  Críticas); fica sempre carregado.

## Arquitetura: julgamento × ofício

A Nicole **pensa**; as skills são as **mãos** dela. O núcleo fica enxuto e cada
ofício vira uma skill carregada sob demanda — a `description` de cada skill diz
*quando* usar, então a Nicole escolhe a certa (ou pergunta se duas competem).

- **Skills de julgamento (nossas)** — destiladas das fontes, em `skills/`:
  - `walkthrough-persona` — revisão de UX/conversão por persona (LIFT/Cialdini/Fogg).
  - `revisao-ui` — finish-gate PASS/HOLD de uma tela implementada.
  - `direcao-video` — direção de vídeo curto (gancho, ritmo, legenda, on-brand);
    decide o que briefar pro editonny.
- **Ofício de terceiro (instalado, não destilado)**:
  - `editonny` — plugin de edição de vídeo local (corte, legenda, render). A
    Nicole dirige; o editonny executa. Ver `fontes.md`.

Distribuição entre projetos: o `meus-agentes` vira um **plugin do Claude Code**
pra Nicole + skills chegarem em qualquer projeto; o editonny entra como plugin à
parte. (A fazer quando formos rodar num projeto real.)

## Como a gente estuda uma fonte

Padrão que funciona e economiza token. Toda vez que chega material novo (um
repositório, uma pasta de agentes, uma lista de links):

1. **Lê só até "Critical Rules".** O topo de cada arquivo (identidade, missão,
   regras) dá a maior parte do valor. O resto (os ~200 linhas) fica pra
   leitura sob demanda, só nos arquivos que valerem.
2. **Caveman 0–10.** Nota curta por achado: o quanto é bom e o quanto ajuda.
   Direto, sem rodeio.
3. **Rankear antes de ler inteiro.** Só os melhores (5 é o alvo) ganham
   leitura completa. Sem encheção de linguiça.
4. **Vira regra só o que é testável.** Entra no agente apenas o que dá pra
   apontar quando foi quebrado. Virou prosa motivacional, fica fora.
5. **Lacuna declarada, não inventada.** Se o material não cobre algo, a gente
   registra como lacuna conhecida em vez de inventar regra sem fonte.

## Formato de um agente

- **Frontmatter** (`name`, `description`) no topo.
- Identidade e personalidade curtas.
- **🚨 Regras Críticas** numeradas, agrupadas por eixo, cada uma testável.
- **Lacunas conhecidas** no fim — o que ainda falta e por quê.

## Git — como arquiteto o código

- **Branch.** Desenvolvo em branch de feature (`claude/...`); não commito
  direto em `main` sem combinar. Subo pra `main` quando o Felipe autoriza.
- **Commit.** Mensagem curta no imperativo. O corpo explica o porquê, não o
  quê. Um assunto por commit.
- **Atribuição.** Todo commit meu termina com o rodapé de co-autoria do Claude
  Code e o link da sessão.
- **Push.** `git push -u origin <branch>`; em falha de rede, retry com backoff.
- **Um arquivo por agente**, nome claro.
