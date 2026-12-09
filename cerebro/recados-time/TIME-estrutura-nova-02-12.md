# Recado pro time inteiro — nova estrutura do estúdio (fechado com o Felipe em 02/12)

> Leia antes da reunião com o **primeiro gerente de vendas (03/12)**. Todo mundo precisa estar
> atualizado e o **teste de edição (`/editar`) tem que rodar** se pedirem. Isto é só o resumo —
> o detalhe mora nas skills citadas.

## O que mudou hoje (02/12)

**1. A Nicole virou maestra do time dela** (só do "Time de edição de vídeo" — **não** da agência
inteira; a agência tem o time de marca do Instagram junto). Disciplina de comando na skill nova
**`editonny-comando`**:
- Orquestra, **não executa** (delega aos subagentes) + mantém **task ledger** (ficha/painel).
- **Fallback em degraus:** primário → escopo reduzido → saída por regra → **HOLD pro Felipe**.
  O sistema **sempre entrega algo**; nunca "quebrou e parou".
- **Eval obrigatório:** nenhuma peça vai pro Felipe sem passar o **Revisor**. Item **[bloqueia]**
  aberto = HOLD.
- **Causa-raiz em 5 passos** quando algo sai errado → o erro vira caso no checklist do Revisor.
- É regra de **comando**, não de edição (edição continua em `editonny-oficio`/`direcao-video`).

**2. Subagente novo — `otimizador`** (6º subagente). Dono de **capa + título + gancho dos 3s +
retenção**. Roda na **etapa 4 em paralelo ao `criativo`**. Ele **propõe** (3 títulos + 2 capas);
quem escolhe é a Nicole no **G2**. Não renderiza, não fala com o Felipe.

**3. O `revisor` virou a porta de eval** — vê a peça como público antes do Felipe. Ganhou item de
capa legível no celular (≤3 palavras, alto contraste, capa+título contam a mesma história).

**4. Trilho do `/editar` atualizado** com essas etapas (criativo+otimizador em paralelo → Nicole
escolhe título/capa no G2 → editor monta → revisor dá PASS/HOLD → entrega → G4 Felipe).

## Time hoje (6 subagentes, fechado 02/12)
`transcritor` · `diretor-de-arte` · `criativo` · `otimizador` (novo) · `editor` · `revisor` (porta de eval).
Chats: **Lucão** (vende/kits) · **Ian** (roteiro) · **Nicole** (edita/orquestra) · **Brainstorm**.

## Pra reunião de vendas (quem usa o quê)
- **Lucão:** o pacote é **10 mídias/empreendimento · R$ 1.300** (ver `cerebro/recados-time/lucao-formato-kit.md`).
  Argumento = **fluxo de 15 dias de postagem** do corretor (01/12), não "10 vídeos soltos".
- **Ian:** roteiro por mídia em `marcas/<emp>/roteiros/<midia>.md`; o Felipe LÊ e aprova todo
  roteiro antes de gravação/voz/render.
- **Nicole:** se pedirem **teste de edição**, roda `/editar` (empreendimento + bruto + modo). O trilho
  prova em arquivo que cada subagente rodou e atualiza o `painel.html`.
- **Todos:** nada publicado/enviado sem "ok" explícito do Felipe (regra 31).

## Onde está documentado
- Quadro raiz: `TUDO DE IA/CLAUDE.md` (já atualizado).
- Casa da Nicole: `Editony -- editor de vídeos/CLAUDE.md` (já atualizado).
- Skills: `editonny-comando`, `editonny-orquestrador`, `editar`; agentes `otimizador.md`, `revisor.md`.
- Miro: ramo do Editonny + painel dos 6 subagentes (igual ao time de Instagram).
