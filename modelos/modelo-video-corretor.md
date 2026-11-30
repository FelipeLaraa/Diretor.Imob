# Modelo de vídeo do corretor: formato D, Story + Esfera (fechado com o Felipe em 10–11/11/2026)

Resumo também está no quadro `TUDO DE IA\CLAUDE.md`. Não rediscutir sem argumento novo.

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

## Animação por tipo de informação (estilos Lemo, `Editony\referencias\estilos-lemo`)
- números/juros → gráfico/barras · localização → transit-map (metrô) · planta → blueprint (navy, desenha sozinha) · prédio → white-model (torres brancas isométricas subindo) · manchete → caption-news.
- Nível V2 é o mínimo (cena HyperFrames, um efeito por fala) + SFX (whoosh, pop, tique, ding).

## Texto e marca
- Fontes: Oswald 700 (números, títulos, CTA) + Barlow Condensed (carimbo, etiquetas, mapa). Legenda desce p/ y≈1420.
- Cores do kit Atmosfera: navy #002030, petróleo #0080a0, ouro #f6a217.
- CTA único: "Comenta ATMOSFERA que eu faço a sua simulação". Sem siglas (Minha Casa Minha Vida por extenso OK). Sem avisos de conformidade. Urgência só verdadeira.

## Voz
- O corretor traz a própria gravação/ideia e a gente edita. Sem gravação: voz IA edge-tts (Antonio corretor / Francisca narradora).

## Entrega
- Sem amostra; 1 arquivo final crf28; Felipe corrige depois. Nada publicado/enviado sem "ok".
- Referências prontas em Downloads: `Atmosfera-3Erros-Story-Esfera-v2.mp4`, `Atmosfera-Um-Dia-Story-Esfera.mp4`, `Atmosfera-Juros-Story-Esfera.mp4`, `Atmosfera-Previa-Final.mp4` (prévia do formato completo: `scratch/serie/pvcomp.py`, `pvscene.py`, `pv3.sh`).

## Armadilhas já resolvidas
- Concat de segmentos: `trim=end_frame` por frame, senão o fundo deriva ~0.2s.
- cv2 seek impreciso → reabrir e `grab()` até o frame.
- SAR diferente no concat → `setsar=1`. Amix: índice `[{i+1}:a]`.
- person.webm: decodificar com `-c:v libvpx-vp9` antes do `-i`.

## Transição padrão (aprovada 26/11)
- **Só uma: Story → rosto na entrada do CTA.** No corte do meio pro CTA, a moldura do Story cresce até a tela cheia: 210×373 em (centro 145,1114) → 1080×1920, inclinação −4°→0°, cantos 22px→0, sombra some, **10 frames, ease in-out**, fundo = último frame do meio congelado. Conteúdo = frame do CTA recortado do crop do Story (140,340,600×1066) até a tela inteira.
- Código de referência: `.claude/scratch/serie/trans.py` (bloco `match`). Punch-in e crash zoom ficam de fora.
