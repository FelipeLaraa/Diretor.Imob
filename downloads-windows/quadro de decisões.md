# Quadro de decisões — todos os agentes do Felipe

Lido automaticamente por qualquer sessão aberta dentro de `TUDO DE IA` (Nicole, Caio e demais).
**Regras:** 1 linha por decisão · teto de 30 linhas · decisão que muda TROCA a linha (não soma) ·
detalhe mora no projeto de cada agente, aqui só o resumo. Quem fecha uma decisão com o Felipe escreve aqui.

## Negócio
- Perfil do Felipe = "social media dos corretores": portfólio pra vender edição de vídeo a corretores (imobiliária/lançamento). Leads de comprador → corretor parceiro.
- Abordagem a corretor é SEMPRE privada: refaz o vídeo ruim dele e manda no direct (rascunho; quem envia é o Felipe). Antes/depois só vai pro perfil se o corretor topar → série "Refiz o vídeo do corretor".

- Kit Lançamento Atmosfera (Downloads/Atmosfera-Kit-Lancamento.pdf + serie/kitpdf.py): SÓ o chat "Kit Lançamento Atmosfera: dono do PDF" altera, e só com pedido do Felipe. Outros agentes: nunca editar; sugestão vai pro Felipe.

## Máquina (Editonny) — fechado em 2026-11-11
- Equipe = 4 chats + 5 subagentes (Revisor, 12/11: avalia toda peça como público antes do Felipe ver). Chats: Lucão (vende, cria os kits) · Ian (roteirista e diretor do passo a passo pro corretor; ex-Hanna) · Nicole (edita e entrega) · Brainstorm (ideias e testes). Subagentes em `Editony\.claude\agents`, sem chat próprio: Diretor de arte, Transcritor, Criativo, Editora de execução, Revisor (nome por função, sem nome de pessoa).
- Modo único = premium (cômodo atrás + pessoa recortada, montado no ffmpeg). Modo rápido excluído. Vídeo de corretor segue o formato D. Ofício na skill `editonny-oficio` (ex-`editonny-modo-rapido`).
- Editar vídeo = comando `/editar` no chat da Nicole: dispara os subagentes na ordem, prova em arquivo que cada um rodou e atualiza o painel (com quem está cada vídeo).
- Painel do Felipe = `Editony -- editor de vídeos\painel.html`. Nicole registra os vídeos pelo `/editar`. Lucão e Ian registram kit e roteiro ao começar, ao parar esperando o Felipe e ao terminar: no WSL, `python3 <Editony>/.claude/tools/painel.py task <id> --quem "Lucão|Ian" --oque "..." [--espera "o que falta do Felipe"] [--feito]`.
- O Diretor de arte serve os 3 chats: kit de marca em `~/Downloads/editonny/marcas/<empreendimento>/` (marca da nossa empresa em `marcas/_empresa/`). Ninguém escolhe fonte ou cor fora do kit.
- Ponte Ian → Nicole: roteiro de cada mídia em `marcas/<empreendimento>/roteiros/<midia>.md`; o `/editar` lê antes da direção.
- Ponte Brainstorm → todos: ideia aprovada vira 1 linha neste quadro + detalhe na skill dona; ideia sem linha aqui não é padrão.

## Vídeo (padrão de entrega)
- Sem avisos de conformidade no vídeo (IA, ilustrativa, móveis, CRECI, fontes em rodapé): o Felipe resolve pessoalmente. Não travar entrega por isso.
- Animação nível V2 é o mínimo (cena custom HyperFrames, um efeito por fala) + SFX (whoosh, pop, tique, ding).
- Voz: áudio de WhatsApp do corretor (2–3 min lendo roteiro) → depois clone de voz (ElevenLabs). Teste sem corretor: voz IA edge-tts Antonio.
- Vídeo de corretor = formato D: rosto em tela cheia no gancho e no CTA; meio = decorado + "Story" do corretor (vídeo 9:16 210×373, cantos arredondados, inclinado −4°, sombra; SEM moldura de celular/barras/ícone; esquerda, termina y1300) + ESFERA do logo como fio (porta, metrô, fim — kit em editonny/marcas/<empreendimento>; script serie/jcompst.py); estilo da animação por tipo de informação (estilos em Editony\referencias\estilos-lemo). Material bruto: G:\Meu Drive\IA DE EDIÇÃO\<empreendimento>.
- Formato D, meio (16/11): 2–3 picos de rosto em tela cheia por Reel na reação forte (ex. "consegue sim", piada, detalhe surpresa) + CTA sempre de rosto. Decorado: usa o vídeo inteiro (tremido, espelho e marca no fundo ok); repetir trecho é ok sem disfarce; desacelerar no máx. 0,75x.
- Transição padrão do formato D (26/11): só o match "Story → rosto" na entrada do CTA (moldura cresce, −4°→0°, 10 frames, ease in-out, sem SFX forte). Punch-in e crash zoom testados e NÃO aprovados. Receita: Editony/referencias/transicoes.md + serie/trans.py.
- Estáticos/posts (17/11): modelo fixo = nível Floyd/Matheus v2: título Oswald enorme em 2 cores + sobretítulo espaçado, ilustração isométrica rica (mapa 3D, degrau, condomínio), foto real do decorado, CTA em pílula, "ARRASTA →". Nunca card plano em fundo liso. Entram também DENTRO dos Reels (fundo/card do meio). O diretor-de-arte faz assim que a transcrição sai, em paralelo à direção da Nicole, e entrega pronto. Fonte: Downloads\Matheus\entrega\estaticos-v2\_src\p.html e Downloads\Floyd\estaticos\_src.
- Qualidade (19/11): entrega na taxa de quadros do bruto (gravou 60 → 60, nunca reduzir) e encode alto (crf17). Sufixo -60fps quando for 60.
- Roteiro (26/11): o Felipe LÊ e aprova todo roteiro antes de qualquer gravação, voz ou render. Sem ok no texto, não produz. Conteúdo comercial: engaja e leva o cliente a conhecer as condições reais; ressalva longa ("não é garantido, depende...") fica pra venda, não pro vídeo. CTA pode ser "comenta PALAVRA que eu te chamo".
- Sem amostra; 1 arquivo final; Felipe corrige depois. Nada publicado/enviado sem "ok" explícito.

## Conteúdo imobiliário
- Público de primeiro imóvel: falar "cabe no bolso", "troca, não soma" (financiamento substitui o aluguel). Sem siglas (HIS, MCMV); falar "Minha Casa Minha Vida" por extenso é OK (educa, passa transparência). Evitar "dinheiro perdido no aluguel".
- Urgência só verdadeira (fim de ano, vendas abertas). Nunca "últimas unidades" sem dado.
- Fontes de vídeo: Oswald 700 (números, títulos, CTA) + Barlow Condensed (carimbo, etiquetas, mapa). Legenda desce p/ y≈1420; Story do corretor à esquerda y≈930–1300.
