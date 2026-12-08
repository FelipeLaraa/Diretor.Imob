# Handoff 2 · Nicole → editor · 2026-11-11-parque-das-perdizes-corretor

**Aprovado pelo Felipe (G1+G2, 11/11):** roteiro (Nicole), visual = folha v2 (`Editony/.claude/scratch/pp/folha/folha-estilo.html`, ABRA e siga à risca), fonte Fraunces.
Vídeo de corretor formato D **sem corretor gravado**: voz IA, e no lugar do Story entra a **Figurinha** com "?".
Entrega: 1 arquivo crf28 <30MB → `/mnt/c/Users/Felipe/Downloads/Perdizes-Corretor-IA.mp4`. Nada publicado.

## Entradas (todas no WSL)
- Voz: `<job>/edit/voz.mp3` (43,7s) · palavras com tempo: `<job>/edit/words.json` · `<job>/transcricao-marcada.md`
- Fotos 1440×900: `~/Downloads/editonny/marcas/parque-das-perdizes/site/` (g*.jpg lazer, p3.jpg planta 2 dorms suíte+terraço) · kit: `.../parque-das-perdizes/kit.md`
- Cards: `<job>/cards-aprovados.json` (fala, palavra-gatilho, fundo, efeito, texto, SFX)
- Referência de código: `.claude/scratch/serie/sc3.py` + `ia.py` + `iaall.sh` (cena HyperFrames única sobre um cut.mp4 de fundo, SFX no project.json) · projeto-modelo `~/Downloads/editonny/2026-11-09-juros-corretor/project`

## Estilo (troca o padrão Oswald/Anton SÓ neste job)
- **Fonte:** Fraunces variável (OFL, google/fonts `ofl/fraunces`) em `project/assets/fonts/`. Títulos: wght 800, `font-variation-settings:"SOFT" 100,"WONK" 1,"opsz" 144`. Realce: itálico wght 500–600. Rótulo pequeno: Barlow Condensed 700 caixa alta `letter-spacing:.32em`.
- **Cores:** musgo `#2c3f22` · verde `#446434` · terracota `#e0703a` · creme `#f3eee2` (texto). Nada de branco puro em título, nada de navy na tela.
- **NENHUMA borda, NENHUM contorno, em nada.** Peças só com preenchimento + sombra suave. Carimbo = bloco cheio inclinado −4°.
- **Legenda:** Fraunces 800 **caixa baixa**, branca, **só sombra** (`0 4px 18px rgba(0,0,0,.65)`), ~104px, centro em y≈1420, máx 14 caracteres/linha, 2–3 palavras por vez, aparece 0,2s antes da fala. 1 palavra-chave por legenda em itálico `#ffb27f` (lista no cards json). Fazer a legenda dentro da cena HTML a partir do words.json (não usar o estilo Anton do motor).
- **Figurinha:** 210×373, raio 31, rotate(−4°), sombra preta 50% blur 14, x=10 y=904, fundo `#2b3326`, "?" Fraunces 210px creme 85%. Visível do início da fala 2 até o fim da fala 8. Na fala 9 vira fundo creme com "Perdizes" em musgo (entra com pop no "Comenta").
- **Selo (no lugar da Esfera):** círculo verde `#446434`, sombra, "Parque / das / Perdizes" Fraunces creme. 3 aparições: entrada (centro, grande, 0,5s antes da fala 2, some em 1,2s), metrô (pequeno 160px no canto sup. esquerdo na fala 3), fim (200px canto inf. direito x≈820 y≈1660 na fala 9 até o fim).
- **Fundo:** foto em tela cheia (cover 1080×1920 com o x0 do kit), Ken Burns lento 1.00→1.06, gradiente escuro em cima e embaixo. Gancho e CTA sem Figurinha no gancho.
- **Grade:** cards no terço de cima (y 200–640), Figurinha à esquerda no meio, legenda embaixo. Nada cobre a legenda.

## SFX (1 por efeito, nunca acima da voz; voz −12 a −6 dB, SFX −24 a −18 dB)
whoosh na troca de assunto · pop nas etiquetas · tique (bem baixo) em cada item da lista do condomínio · thud no carimbo · moeda na fala 7 · ding no CTA. Loudness final −14 LUFS, pico −1.

## Quality gate (contact sheet 1fps tile=10x6, OLHE)
Sem contorno em nada · Fraunces carregou (não caiu pra serif padrão) · acentos ok (ô, ã, í, á) · 1 card por vez no topo · Figurinha nas falas 2–8 e balão na 9 · selo nos 3 pontos · legenda sem erro e sem tapar nada · foto certa na fala certa · nenhum aviso na tela.

## Tempos (transcritor, 11/11)
Início das falas (s): F1 0.00 · F2 7.14 · F3 10.71 · F4 16.36 · F5 21.37 · F6 27.66 · F7 30.61 · F8 35.52 · F9 37.78 · voz termina 40.16.
**Duração final = 41.4s** (corta o silêncio do fim do voz.mp3; CTA segura 1,2s depois da última palavra). Pausa em F1 entre "aluguel?" (2.74) e "Olha" (3.65): o título "Barra Funda" entra no "Barra".
