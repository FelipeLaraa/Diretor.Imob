---
name: kit-lancamento
description: Modus operandi do dono do "Kit Lançamento" — o PDF que vende ao corretor o pacote de 10 mídias de Instagram de um empreendimento (piloto Atmosfera Jaguaré). Carregar quando a sessão for a dona do Kit, quando o Felipe pedir mudança no PDF/proposta ao corretor, ou ao montar o kit de um empreendimento novo. Tem a escalação de 7 agentes do Banco de Talentos, a ordem de trabalho, as regras de texto e como gerar o PDF.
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
- Uma palavra só de chamada (no piloto: ATMOSFERA) e um destino só (WhatsApp do corretor).
- Preço do pacote, prazo e condição: só com valor dado pelo Felipe.

## 4. Estrutura atual (v2, 6 páginas, paisagem 1754×1240)

1 Capa · 2 O caminho até a visita · 3 Reels · 4 Feed (2 fotos + 2 carrosséis) · 5 Stories · 6 O pacote.
Folhas detalhadas (frases, mensagens prontas, calendário) entram depois, como anexo. A v1 de 13
páginas está em `kitpdf_v1.py` e `Downloads\Atmosfera-Kit-Lancamento-v1.pdf`.

## 5. Como gerar

- Fonte: `.claude/scratch/serie/kitpdf.py` (PIL; fontes em `.claude/scratch/serie/fonts`).
- Rodar (Git Bash): `export MSYS_NO_PATHCONV=1; wsl -d Ubuntu -- bash "/mnt/c/Users/Felipe/Desktop/TUDO DE IA/Editony -- editor de vídeos/.claude/scratch/serie/kp.sh"`
- Sai em `C:\Users\Felipe\Downloads\Atmosfera-Kit-Lancamento.pdf`; prévias `kp00..kpNN.png` vão pro
  scratchpad da sessão (caminho fixo dentro do `kp.sh`: trocar pelo scratchpad da sessão atual).
- **Armadilhas:** ✓ e → não existem nas fontes (usar bolinha desenhada e ">"). Trecho longo de Python
  com aspas curvas não passa por heredoc no Bash: gravar com a ferramenta de arquivo. Texto que pode
  estourar caixa usa `fit()` (reduz a fonte até caber).

## 6. Pendências do piloto Atmosfera

- Valor e prazo do pacote (destrava a página 7 e o Pricing Analyst).
- Confirmar se R$ 315 mil é "a partir de".
- Corretor: gravar o Reel 2, tirar a foto no decorado, mandar os horários de visita.
