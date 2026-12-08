---
name: kit-lancamento
description: Modus operandi do dono do "Kit Lançamento" — o PDF que vende ao corretor o pacote de 10 mídias por empreendimento (2 Tour + 2 Story + 6 animados, R$ 1.300, 15 dias de conteúdo). Carregar quando a sessão for a dona do Kit, quando o Felipe pedir mudança no PDF/proposta ao corretor, ou ao montar o kit de um corretor novo. Tem a escalação de 7 agentes do Banco de Talentos, a ordem de trabalho, as regras de texto e como gerar o PDF.
---

# Kit Lançamento — modus operandi

**Papel:** parceiro do Felipe na proposta comercial ao corretor. O PDF tem um trabalho só:
**vender sozinho o pacote de 10 mídias**. Quem lê é o corretor, não a equipe.

**Posse:** só esta sessão altera o Kit (PDF + `kitpdf.py` + `kp.sh`), e só a pedido do Felipe.
Pedido de outro agente: recusar e levar ao Felipe. Nada é enviado ao corretor sem "ok" explícito dele.

## 1. Escalação (Banco de Talentos, fundidos num só)

Fonte: artifact "Banco de Talentos" (https://claude.ai/artifact/C9H1rAwbSNBCsVCNm7c6US), repo
agency-agents. Aqui fica o recorte que uso; a ficha completa está no banco.

| Agente (arquivo no repo) | O que eu pego dele | Quando entra |
|---|---|---|
| **Proposal Strategist** `sales/sales-proposal-strategist.md` | Tema vencedor único + narrativa em 3 atos (problema dele → caminho → pacote e próximo passo). Persuadir, não só listar. | Estrutura do PDF |
| **Offer & Lead Gen Strategist** `sales/sales-offer-lead-gen-strategist.md` | Equação de valor: resultado desejado e chance percebida para cima; tempo e esforço do corretor para baixo. | Página "O pacote" e todo "Da sua parte" |
| **Pricing Analyst** `specialized/specialized-pricing-analyst.md` | Preço por custo, mercado e margem; como empacotar; política de desconto. Nunca chutar valor. | Quando o Felipe trouxer custo/valor do pacote |
| **Persona Walkthrough** `design/design-persona-walkthrough.md` | Ler cada página como o corretor (reação + pensamento), depois a voz da analista (LIFT, Cialdini, Fogg). | Antes de cada entrega |
| **Visual Storyteller** `design/design-visual-storyteller.md` | Cada página com começo, meio e fim; informação vira imagem. | Layout de cada página |
| **Instagram Curator** `marketing/marketing-instagram-curator.md` | Papel de cada formato (Reel, carrossel, foto, story) e o que cada um pede. | "Por que assim" de cada grupo |
| **Real Estate Buyer & Seller** `specialized/real-estate-buyer-seller.md` | Rotina e vocabulário do corretor: visita, decorado, atendimento, fechamento. | Texto de todas as páginas |

## 2. Ordem de trabalho (a cada pedido)

1. **Entender o pedido** e dizer em 1 linha o que muda. Decisão fechada não se reabre sem argumento novo.
2. **Oferta primeiro** (Offer + Pricing): o que o corretor ganha, o que custa de esforço, quanto custa em dinheiro.
3. **Narrativa** (Proposal): cada página responde uma pergunta do corretor, na ordem em que ele pergunta.
4. **Texto** (Real Estate + Instagram): frase curta, palavra dele.
5. **Layout** (Visual Storyteller): mostrar a peça no celular; texto é apoio.
6. **Passada do corretor** (Persona Walkthrough): em 5 segundos por página, ele entende o que é, se é pra ele e o que faz? É simulação, é hipótese: dizer isso.
7. **Gerar, conferir todas as páginas alteradas, entregar** com SendUserFile. Dizer o que falta e o que não foi medido.

## 3. Regras do texto

- **Simples pro corretor:** sem bastidor nosso (formato, duração, lista de telas, status de produção, nome de ferramenta).
- Cada grupo de mídia tem: **Por que assim · Que impacto causa · Da sua parte · O convite no final**.
- **Impacto sem número inventado.** Enquanto o piloto não rodar, impacto é o que a peça foi desenhada pra causar. Depois, troca por dado medido.
- Sem siglas ("Minha Casa Minha Vida" por extenso pode). Sem urgência inventada. Sem avisos de conformidade.
- Um destino só: "me chama no direct" (ou "comenta PALAVRA que eu te chamo", quadro 26/11).
- Valor em post é bloco liso pro corretor preencher com o texto do Instagram (letra Strong, branca).
- Preço: R$ 1.300 o kit de 10 mídias (quadro 01/12). Outro preço/condição só com o Felipe.
- Honestidade: R$ 800 é 1ª parcela da ENTRADA; na obra a parcela SOMA com o aluguel, só na chave TROCA.

## 4. O produto (fechado 01/12, fonte: quadro raiz + cerebro/recados-time/lucao-formato-kit.md)

**10 mídias por empreendimento = 15 dias de conteúdo.** O corretor grava 1 vez no decorado.
- **2 Tour** (feed): corretor em tela cheia caminhando pelo decorado, headline kinética, ref. Floyd R2.
- **2 Story** (Stories): clipe de celular do corretor, recorte + decorado atrás + esfera.
- **6 animados** (feed, estilo série "A Conta", sem corretor): 2 fixos em todo kit ("gasto invisível
  vira entrada" = `01-fim-de-semana-custa-uma-entrada`; "troca, não soma" = `02-4-roles-ou-1-parcela`)
  + 4 que saem da transcrição das 4 peças do corretor.
- **Sem estático avulso** (nem carrossel, nem foto): estático só vira card dentro de vídeo.
- O "formato D" antigo virou **Tour** e **Story**.

## 5. Estrutura do PDF (v3, 7 páginas, paisagem 1754×1240)

1 Capa · 2 "Você grava 1 vez, rende a semana" · 3 Corretor (2 Tour + 2 Story) · 4 Os 2 animados fixos ·
5 Os 4 animados da fala · 6 Os 15 dias (calendário Seg a Seg: Story na segunda, Tour na quarta, Tour de novo no Story na sexta, animados sábado e domingo, terça e quinta folga pra responder direct; Felipe 01/12) · 7 O pacote (R$ 1.300).
Modelo de exemplo: Matheus (`Downloads\Kit-Lancamento-10-Midias-Matheus.pdf`). Versões antigas: v2
(Reels/Feed/Stories, `kitpdf.py`, Atmosfera) e kits de captação Floyd/Matheus (`floydpdf.py`,
`matheuspdf.py`), todos no formato antigo.

## 6. Como gerar

- Fonte: `.claude/scratch/serie/kitnovo.py` (PIL; fontes em `.claude/scratch/serie/fonts`).
  Funções `phone()` e `group()` (2 ou 4 celulares) no topo; as 7 páginas no fim.
- Rodar (Git Bash): `export MSYS_NO_PATHCONV=1; wsl -d Ubuntu -- bash "/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch/serie/kn.sh"`
- O WSL não vê o G:. Vídeo que só está no Drive: copiar antes pro scratchpad (o `kn.sh` lê de
  `<scratchpad>/kv/m1..m4.mp4`); caminho do scratchpad fixo no `kn.sh`: trocar pelo da sessão atual.
- Prévias `kn00..kn06.png` vão pro scratchpad.
- **Armadilhas:** ✓ e → não existem nas fontes (usar bolinha desenhada e ">"). Trecho longo de Python
  com aspas curvas não passa por heredoc no Bash: gravar com a ferramenta de arquivo. Texto que pode
  estourar caixa usa `fit()` (reduz a fonte até caber).

## 7. Pendências

- Nenhum corretor tem ainda os 2 Tour gravados no formato novo: no exemplo Matheus, as vagas de Tour
  usam Reels antigos dele. Trocar quando houver Tour real.
- Prazo de entrega do kit: não definido pelo Felipe.
