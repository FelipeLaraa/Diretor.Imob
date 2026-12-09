# Modelo de vídeo do corretor: 2 formatos — TOUR e STORY

> Tour fechado com o Felipe em **01/12/2026**; Story fechado em **10–11/11/2026**.
> Resumo também está no quadro `TUDO DE IA\CLAUDE.md`. Não rediscutir sem argumento novo.

## Qual formato usar (o material decide — carimbar na transcrição)
- **TOUR** → o corretor **gravou no decorado** (anda pelos cômodos, walk-and-talk). É o formato das peças de **feed** do Kit Lançamento.
- **STORY** → só há **clipe de celular** do corretor (sem acesso ao decorado). É o formato da **captação** ("Refiz o vídeo do corretor") e das peças de **Stories do Instagram** do Kit.

No Kit Lançamento, as 4 peças do corretor saem da MESMA gravação: **2 Tour (feed) + 2 Story (Stories)**.

---

# FORMATO TOUR (ref.: Floyd R2 — Drive `IA DE EDIÇÃO/Diretor. Imob/Acervo do Ian/editados/Floyd-R2-*`; regras em `referencias/floyd-r2-black-friday.md`)

O corretor é o protagonista **em tela cheia o vídeo todo**, caminhando pelo decorado real. **Não tem recorte, não tem Story inset, não tem esfera** — ele já está fisicamente no cômodo.

## Estrutura (9:16, ~30–60s)
| Trecho | Tela |
|---|---|
| Gancho (frase 1) | corretor em tela cheia no decorado + **headline kinética** grande; opcional inset de foto ("olha o que ele comprou") |
| Meio (frases 2–n) | ele mostra cada cômodo **ao vivo** (cozinha, quarto, closet, banheiro); a headline troca por beat |
| CTA (última frase) | rosto em tela cheia + **"ME CHAMA / no direct"** |

## Padrão travado do Tour
- **Headline kinética**: enorme, **2 cores com contorno** (ex. navy + ouro/amarelo), no **topo** (grade de 9), trocando **no ritmo da fala** — uma por beat. Oswald 700. É o "device" principal do Tour (no lugar dos cards do premium).
- **Legenda**: palavra por palavra, branca, contorno, **embaixo (y≈1420)**.
- **CTA**: "me chama no direct" com rosto em tela cheia (equivale ao "Comenta X" — CTA único do empreendimento vale).
- **Cores**: do **kit do empreendimento** (não a paleta dinamico).
- **Sem**: recorte de pessoa, Story inset −4°, esfera, fundo montado, avisos na tela.
- **Decorado tremido/espelho/marca no fundo** não descarta trecho (igual Story); repetir trecho ok sem disfarce; desacelerar no máx. 0,75x.

## Ofício do Tour (o que muda vs. premium)
Reaproveita o trilho, mas **pula** o recorte (etapa 5) e a montagem person-sobre-cômodos (etapa 7) — o corretor já é a imagem. Caminho: corte do bruto do decorado → **cena custom HyperFrames** com as headlines kinéticas no topo (seção 6 do ofício) → legenda palavra-a-palavra → CTA. Detalhe em `editonny-oficio` (bloco "Tour"). Armadilhas de decorado em tela cheia já mapeadas em `armadilhas.md` (Matheus/Floyd, 16–19/11).

---

# FORMATO STORY (ex-"formato D", fechado 10–11/11/2026)

Quando só há o clipe de celular do corretor: recorte dele + decorado/planta/gráfico de fundo + Story inset + Esfera.

## Estrutura (9:16, ~60s)
| Trecho | Tela | Gravação |
|---|---|---|
| Gancho (frase 1) | rosto do corretor em tela cheia, dentro do apê (sala) | Etapa 1, tripé, em pé |
| Transição de entrada | ESFERA do logo abrindo (porta) | Etapa 2, lá fora sem falar: fachada, portaria, chave na porta |
| Meio (frases 2–6) | decorado/planta/gráfico/mapa em tela cheia + "Story" do corretor no canto | Etapa 3, parado, olhando pro celular |
| CTA (última frase) | rosto em tela cheia, varanda | Etapa 1 |

## Story do corretor (layout final travado)
- Vídeo do corretor 9:16 reduzido a **210×373**, cantos arredondados, **inclinado −4°**, **sombra** (preto 50%, boxblur 14).
- **SEM moldura de celular, SEM barras, SEM ícone.** Só o vídeo com sombra.
- Posição: **esquerda, y≈904–1300** (overlay x=10 y=904; sombra x=14 y=920). Termina antes da legenda.
- Crop do rosto: `FACE="140 340 600"` (CH = CW·373/210). Máscara `/tmp/st_frame.png` (gerada por `scratch/story.py`).
- Script: `.claude/scratch/serie/jcompst.py` (env `JOB`, `FACE`; dicionário `PL` em `pl.py`). Renders: `r3s.sh` / `sall.sh`.

## Esfera (fio condutor)
- Camadas PNG 24fps em `~/Downloads/editonny/2026-11-10-erros-esfera/{intro,mini2,outro}`; kit por empreendimento em `~/Downloads/editonny/marcas/<empreendimento>`.
- intro em T0−0.55 (porta) · mini2 no início do grupo metrô, overlay 40:390 (`-stream_loop 1` se >7.67s) · outro em D−0.97 (fim).

## Picos de rosto e decorado (Felipe, 16/11)
- **Picos de rosto:** 2–3 por Reel, 2–3 s cada, rosto em tela cheia no lugar do Story (o card do topo pode ficar), na reação mais forte ("consegue sim", piada, detalhe surpresa, dado-chave). **CTA final sempre de rosto.**
- **Decorado:** usa o vídeo inteiro; tremido, espelho, aviso de papel e marca no fundo NÃO descartam trecho. Faltou imagem: repete sem disfarce OU desacelera no máx. 0,75x.

## Transição padrão do Story (aprovada 26/11)
- **Só uma: Story → rosto na entrada do CTA.** No corte do meio pro CTA, a moldura do Story cresce até a tela cheia: 210×373 em (centro 145,1114) → 1080×1920, inclinação −4°→0°, cantos 22px→0, sombra some, **10 frames, ease in-out**, fundo = último frame do meio congelado. Conteúdo = frame do CTA recortado do crop do Story (140,340,600×1066) até a tela inteira.
- Código: `.claude/scratch/serie/trans.py` (bloco `match`). Punch-in e crash zoom ficam de fora.

---

# Comum aos dois formatos

## Animação por tipo de informação (estilos Lemo, `Editony\referencias\estilos-lemo`)
- números/juros → gráfico/barras · localização → transit-map (metrô) · planta → blueprint (navy, desenha sozinha) · prédio → white-model (torres brancas isométricas subindo) · manchete → caption-news.
- Nível V2 é o mínimo (cena HyperFrames, um efeito por fala) + SFX (whoosh, pop, tique, ding).

## Texto e marca
- Fontes: Oswald 700 (números, títulos, CTA) + Barlow Condensed (carimbo, etiquetas, mapa). Legenda desce p/ y≈1420.
- Cores do kit Atmosfera: navy #002030, petróleo #0080a0, ouro #f6a217.
- CTA único: "Comenta ATMOSFERA que eu faço a sua simulação" / "me chama no direct". Sem siglas (Minha Casa Minha Vida por extenso OK). Sem avisos de conformidade. Urgência só verdadeira.

## Voz
- O corretor traz a própria gravação/ideia e a gente edita. Sem gravação: voz IA edge-tts (Antonio corretor / Francisca narradora).

## Entrega
- Sem amostra; 1 arquivo final crf17; Felipe corrige depois. Nada publicado/enviado sem "ok".
- Referências Story prontas em Downloads: `Atmosfera-3Erros-Story-Esfera-v2.mp4`, `Atmosfera-Um-Dia-Story-Esfera.mp4`, `Atmosfera-Juros-Story-Esfera.mp4`, `Atmosfera-Previa-Final.mp4`. Referência Tour: os 3 vídeos do Floyd R2 (Completo/Tour/BlackFriday).

## Armadilhas já resolvidas
- Concat de segmentos: `trim=end_frame` por frame, senão o fundo deriva ~0.2s.
- cv2 seek impreciso → reabrir e `grab()` até o frame.
- SAR diferente no concat → `setsar=1`. Amix: índice `[{i+1}:a]`.
- person.webm: decodificar com `-c:v libvpx-vp9` antes do `-i` (só Story).
