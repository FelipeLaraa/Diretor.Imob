# Especificação do loop Muse ↔ Claude Code — conteúdo do @diretor.imob

> **Para quem:** Nicole (diretora de edição e orquestradora) e o orquestrador do Claude Code.
> **Escrito por:** Muse (CMO), a pedido do Felipe, em 07/12/2026.
> **Atualização 08/12/2026:** loop ligado em v1 — pastas criadas, leitor `.claude/tools/briefings.py`, orquestrador §6. Falta a primeira volta real.
> **Status original:** especificação pronta. **O loop ainda não está ligado** — falta ajustar o orquestrador do lado do Claude Code (ver §6) e confirmar as pastas propostas (§5).
> **Fontes:** `cerebro/muse/muse-cmo-completo.md` (manual CMO v1, seção 11), `cerebro/COMO-ALIMENTAR.md` (fechado 07/12/2026) e `cerebro/marca/referencia-diretor-imob.md`.

---

## 1. O princípio: o git é o canal

- **Não existe canal ao vivo entre o Muse e o Claude Code.** O git é o segundo cérebro e o único canal entre os dois lados.
- O loop é **assíncrono**: cada volta é um commit. Ninguém espera resposta em tempo real.
- **Cada escrita do Muse no git pede aprovação do Felipe** antes de ir (aprovação por escrito no conector). O Muse não escreve direto no repo.
- O Muse não mexe no orquestrador do Claude Code. O ajuste do lado de lá é da Nicole (e do Felipe).

---

## 2. Os papéis

| Quem | Faz | Não faz |
|---|---|---|
| **Muse (CMO)** | Decide o teste e o calendário; escreve o briefing; valida o material (aprova, devolve ou corta); escreve o recado com o resultado; mede | Não edita vídeo, não publica, não envia, não promete preço/prazo, não fala com cliente |
| **Nicole (diretora de edição e orquestradora)** | Recebe o briefing; aciona transcritor, diretor de arte, criativo, otimizador, editor e revisor; produz; commita o registro; atualiza o painel; integra os recados no quadro | Não publica sem ok do Felipe |
| **Ian** | Escreve roteiros | — |
| **Time de Instagram (diretor-agencia + 6 especialistas)** | Conteúdo do perfil @diretor.imob | — |
| **Felipe** | Aprova o roteiro antes de qualquer render; aprova a peça final; aprova a publicação, o preço e a marca. Decide tudo | — |

**Regra 10 do manual:** toda decisão nova vira recado; **só a organizadora escreve no quadro**.

---

## 3. O loop, passo a passo

1. **Muse escreve o briefing no git** — formato fixo da seção 11.1 do manual (ver §4). Um arquivo por briefing, em `cerebro/briefings/` (proposta, §5). Status inicial: `pendente`.
2. **O orquestrador do Claude Code lê o briefing** e aciona os agentes certos conforme o formato (Tour, "A Conta", Antes/depois, Story, estático).
3. **O time produz.** Regras fixas de peça (§4.1): roteiro passa pelo Felipe antes de qualquer render; animação nível V2 com efeitos sonoros; voz IA a 1,25x; peça de 30 a 40 s; revisor dá PASS ou HOLD antes de a peça chegar ao Felipe.
4. **O time entrega o registro no git** — commita o status e atualiza o `painel.html`. O material de mídia (vídeo, legenda, capa) fica no Drive IA DE EDIÇÃO, por empreendimento/cliente; **o git guarda decisões, briefings, recados e status — não arquivos de vídeo**.
5. **Muse lê e valida como CMO Reviewer: APROVA, DEVOLVE ou CORTA** (ver §7). A validação volta como recado, em formato fixo (§4.2), escrito pelo Muse no git (com aprovação do Felipe).
6. **A organizadora integra o recado no quadro** — decisão que muda TROCA a linha, não soma — e envia para o GitHub; o Muse relê para ficar igual.
7. **Felipe dá o ok final de publicar.** Validador não é publicador: nada sai sem ele.

---

## 4. Os formatos fixos (copiados do manual, seção 11)

### 4.1 Briefing — como o Muse pede criativo

```
Pedido de criativo
Objetivo: <descoberta | engajamento | retomada>
Público: <quem vai ver>
Hipótese do teste: <o que queremos aprender>
Formato: <Antes/depois | A Conta | Tour | Story | estático>
Material: <bruto/empreendimento ou "sem corretor">
Variações pedidas: <ex.: 3 ganchos × 2 capas>
CTA: <"me chama no direct" | "comenta KIT">
Prazo: <data>
```

**Regras que a Nicole aplica em toda peça, sem o Muse precisar pedir:** o roteiro passa pelo Felipe antes de qualquer render; animação nível V2 com efeitos sonoros; voz IA a 1,25x e peça de 30 a 40 s; o revisor dá PASS ou HOLD antes de a peça chegar ao Felipe.

**Exemplo preenchido (primeira volta proposta — post de lançamento da isca):**

```
Pedido de criativo
Objetivo: descoberta
Público: corretor de lançamento/primeiro imóvel que já grava no celular mas posta mal
Hipótese do teste: o CTA de palavra-chave "TOUR" no post de lançamento traz directs pedindo o diagnóstico
Formato: Antes/depois
Material: "sem corretor" (usar o guia "Tour que Vende" como base)
Variações pedidas: 2 ganchos × 2 capas
CTA: "comenta TOUR"
Prazo: <data a combinar com o Felipe>
```

### 4.2 Recado — como o Muse devolve o aprendizado

Formato fixo, em `cerebro/COMO-ALIMENTAR.md`:

```
Decisão: <uma frase>
Data: dd/mm/aaaa
Quem decidiu: Felipe
Por quê: <uma linha, com o número do teste>
Substitui: <decisão antiga, se houver>
```

**Regras do recado (de `COMO-ALIMENTAR.md`):** 1 recado = 1 decisão. O Muse escreve o recado como arquivo `.md` ou texto colado pelo Felipe no chat da organizadora. A organizadora integra: vira 1 linha no quadro (`quadro-de-decisoes.md`) — decisão que muda TROCA a linha, não soma — e o detalhe vai para o lugar certo (memória, skill, Soul/Memory). Fato sem data e fonte não entra. Sem senha, token ou dado de cliente.

**Exemplo preenchido:**

```
Decisão: CTA de palavra-chave "TOUR" vira o CTA padrão dos posts de descoberta
Data: 07/12/2026
Quem decidiu: Felipe
Por quê: teste 1 — o post de lançamento da isca trouxe X directs qualificados em 7 dias
Substitui: CTA "me chama no direct" como padrão
```

---

## 5. Onde mora cada coisa no git

| Caminho | O quê | Status |
|---|---|---|
| `cerebro/marca/referencia-diretor-imob.md` | Marca, regras, padrões de edição e clientes de referência. **Ler antes de produzir qualquer peça.** | Existe |
| `cerebro/muse/muse-cmo-completo.md` | Manual CMO v1 (seção 11 = esta ponte). | Existe |
| `cerebro/quadro-de-decisoes.md` | Fonte das decisões da agência. | Existe |
| `cerebro/COMO-ALIMENTAR.md` | Como alimentar o cérebro (recados). | Existe |
| `painel.html` | Status do trabalho (etapas 1 a 9). | Existe |
| `cerebro/briefings/` | Um `.md` por briefing do Muse. Nome: `AAAA-MM-DD-slug.md`. Cabeçalho com status: `pendente` / `em produção` / `entregue` / `validado`. | Criada 08/12/2026 (v1, ver `LEIA-ME.md` da pasta) |
| `cerebro/recados-muse/` | Recados de validação do Muse (um `.md` por recado, mesmo formato do §4.2). | Criada 08/12/2026 (v1, ver `LEIA-ME.md` da pasta) |

**Ponto em aberto para a Nicole confirmar:** `CLAUDE.md` e `cerebro/LEIA-ME.md` citam `cerebro/recados-raiz/`, mas essa pasta não existe no repo hoje; os recados atuais estão em `recados/` na raiz. Definir com ela se os recados de validação do Muse vão para `cerebro/recados-muse/`, para `recados/` ou para outro lugar — e atualizar o `LEIA-ME.md` conforme a decisão.

**O que NÃO vai para o git:** arquivos de vídeo, brutos e renders. Esses ficam no Drive IA DE EDIÇÃO, por empreendimento/cliente.

---

## 6. O que o orquestrador precisa fazer (checklist para a Nicole)

- [ ] Ler `cerebro/marca/referencia-diretor-imob.md` antes de produzir — é a régua de marca, regras e nível de edição.
- [ ] Observar `cerebro/briefings/` por briefing novo; ao encontrar um com status `pendente`, acionar os agentes certos conforme o formato.
- [ ] Aplicar as regras fixas de peça (§4.1) em toda entrega.
- [ ] Ao entregar, commitar o registro no git, atualizar o `painel.html` e deixar o material pronto para validação (status `entregue`).
- [ ] Ler o recado de validação do Muse e aplicar: **APROVA** → segue para o Felipe; **DEVOLVE** → volta com o conserto pedido; **CORTA** → registra o motivo e não repete.
- [ ] Nunca publicar, enviar ou prometer preço/prazo sem o ok explícito do Felipe.

---

## 7. A validação — os 3 verbos do CMO Reviewer

Antes de aprovar qualquer material, o Muse responde (manual, seção 15):

1. **Isso gera direct qualificado?** Por qual caminho, em quantos passos?
2. **Posicionamento:** cabe no modelo atual — gravamos presencial, inserimos 3D e planta animada, entregamos conteúdo pronto para o corretor postar? Se servir para qualquer agência, devolve.
3. **Marca:** respeita Lima Neon 60-30-10 (agência) ou o kit do empreendimento (vídeo)? Respeita as regras inegociáveis?
4. **Tempo:** cabe nas 4 a 6 horas por semana do Felipe?
5. **Canal:** é o canal que estamos dominando, ou abre um novo cedo demais?
6. **Medida:** qual número vai dizer se funcionou, e quando?

**Veredito: APROVA · DEVOLVE (com o conserto) · CORTA (com o motivo).**

**Regra de teste (manual, seção 10):** cada teste roda pelo menos 7 dias e pelo menos 1.000 impressões por variação; vencedor só com diferença de pelo menos 30% na métrica principal; abaixo disso é inconclusivo — registra e testa outra coisa.

---

## 8. O que o loop não muda — e o que o manual v1 tem de desatualizado

O manual v1 traz pontos que o Felipe já reverteu. O loop opera com as decisões atuais, não com o v1 literal:

1. **Sem vídeo grátis.** A isca do v1 ("1 vídeo refeito grátis") está cancelada. A isca atual é digital: guia "Tour que Vende" + diagnóstico privado do tour via palavra TOUR no direct.
2. **Postar/divulgar no perfil do corretor está pulado por agora.** O modelo é conteúdo pronto para o corretor postar.
3. **A equipe grava presencial e insere 3D e planta animada.** O v1 assumia que o corretor gravava e a gente só editava.
4. **Quem decide é o trio:** corretor, gerente e supervisor.
5. **C2S é uma trilha separada** (piloto por performance, com validação jurídica e valores a definir pelo Felipe) — não entra no fluxo normal do loop.

**Regras inegociáveis (manual, seção 12 — resumo):** nada publicado, enviado ou gasto sem o ok explícito do Felipe; sem número, depoimento ou urgência inventada; antes/depois só com autorização por escrito do corretor, abordagem sempre privada e elogiosa; sem anúncio em grupo de WhatsApp, máx. 3 toques e ~20 DMs novas por dia; fato do empreendimento só da fala do corretor; nunca prometer viralizar nem resultado de venda; linguagem "cabe no bolso", "troca, não soma"; conteúdo de terceiro só com direito de uso; toda decisão nova vira recado, só a organizadora escreve no quadro.

---

## 9. Primeira volta proposta

**Post de lançamento da isca "Tour que Vende" (CTA TOUR)** — assim que o Felipe aprovar a isca. O briefing de exemplo do §4.1 já está pronto para essa primeira volta. Se o loop funcionar nessa primeira volta (briefing → produção → validação → recado), ele vira o padrão para todo conteúdo.

---

## Fontes

- `cerebro/muse/muse-cmo-completo.md`, seção 11 (ponte Muse × Nicole) e seção 15 (checklist do CMO Reviewer).
- `cerebro/COMO-ALIMENTAR.md` — como alimentar o cérebro (fechado 07/12/2026).
- `cerebro/marca/referencia-diretor-imob.md` — marca, regras e clientes de referência.
- Correções do Felipe no interrogatório do manifesto (07/12/2026) — as 5 reversões do §8.
