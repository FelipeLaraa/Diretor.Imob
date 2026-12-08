# Handoff 2 · Nicole → editor · 2026-11-12-floyd-jaguare (CLIENTE REAL, 1º do estúdio)

Aprovado pelo Felipe (12/11): visual = folha `C:\Users\Felipe\Desktop\TUDO DE IA\Editony -- editor de vídeos\.claude\scratch\pp\folha\folha-floyd-src.html` (ABRA e siga) · kit `~/Downloads/editonny/marcas/floyd-jaguare/kit.md` (se ainda não existir, a folha manda) · direção `<job>/direcao.md` · efeitos `<job>/criativo.md` (**use sempre a opção A / recomendada** de cada beat e de cada gancho).
Entrega: 3 arquivos crf28 <30MB em `/mnt/c/Users/Felipe/Downloads/Floyd/`:
`Floyd-Reel1-Principal.mp4`, `Floyd-Reel2-Tour.mp4`, `Floyd-Reel3-Passos.mp4`. Nada publicado.

## Estilo (este cliente)
- Oswald 700 (títulos, números, CTA, **legenda**) + Barlow Condensed 700 caixa alta espaçada (rótulos). Fontes em `project/assets/fonts/` (google/fonts OFL).
- navy #0D2238 · azul #2F6FA8 · ouro #F2B33D · texto branco. **Nenhuma borda/contorno.** Só preenchimento + sombra.
- **Legenda:** Oswald 700 CAIXA ALTA, branca, só sombra (`0 4px 18px rgba(0,0,0,.7)`), ~96px, centro y≈1420, máx 14 caract./linha, 2–3 palavras, entra 0,2s antes. 1 palavra-chave por legenda em ouro. Grafia: "Villa-Lobos", "Marginal Pinheiros", "Caixa", "R$ 800". Legenda feita na cena HTML a partir de words (rodar Whisper no áudio final de cada Reel).
- **Pino "Jaguaré":** pílula navy + bolinha ouro + "JAGUARÉ" Oswald; grande no gancho (topo, centro), pequeno (canto sup. esq. x40 y60) no meio, de volta no fim. Fio da série. Ideia do criativo "pino anda entre os Reels": faça se couber sem atrasar.
- **Story do Floyd:** 210×373, raio 31, rotate(−4°), sombra, x=10 y=904, vídeo do rosto dele (Reel 1: o próprio trecho falado, em sincronia). SEM moldura/barras/ícone.
- Carimbo = bloco ouro cheio −4°, texto navy. CTA = "ME CHAMA" + bloco ouro "NO DIRECT" rotate(−2°) + "que eu te passo o seu cenário" Barlow.
- Grade: cards no terço de cima (y 180–640), rosto/Story no meio, legenda embaixo. Nada cobre a legenda.
- SFX 1 por efeito, abaixo da voz (voz −12 a −6 dB, SFX −24 a −18). −14 LUFS, pico −1.

## Reel 1 · Principal (formato D, áudio do Floyd)
Base: `<job>/r1/edit/fala.mp4` (24,47s, SDR 1080×1920, já cortado). Blocos: A 0–12,40 (9398) · B 12,40–21,55 (9395) · C 21,55–24,45 (9398). Final = 24,45 + 1,0s de respiro no CTA.
| Tempo | Fundo | Efeito (criativo.md A) |
|---|---|---|
| 0–4,4 gancho | rosto tela cheia | pino Jaguaré grande topo; no "800" (~3,1s) contador R$ 0→800 trava + moeda; etiqueta "DE ENTRADA" |
| 4,4–12,4 | decorado `sdr/IMG_9389.mp4` (cozinha ~18–24s do clipe, sala) tela cheia + Story do Floyd | "ATÉ 100%" financiado (no "100%" ~6,6s) · etiqueta "SIMULAÇÃO NA CAIXA" (~10,3s) |
| 12,4–21,55 local | maquete/stand `sdr/IMG_9399/9401` → mapa navy estilizado + Story | 3 pinos ouro caem nos nomes: Parque Villa-Lobos (~13,2) · Marginal Pinheiros (~14,1) · Estação Villa-Lobos (~15,0); linha tracejada; "norte e sul" (~19,0–21) duas setas |
| 21,55–25,45 CTA | rosto tela cheia | ME CHAMA / NO DIRECT / que eu te passo o seu cenário + ding; pino pequeno no fim |

## Reel 2 · Tour (sem fala, ~20s)
Base: `sdr/IMG_9389.mp4` (26s; corte os giros mais rápidos ou 1,3x pra ~16s) + `sdr/IMG_9399/9400/9401` (~4s no fim). Trilha suave instrumental (do acervo do editonny) + SFX.
Cards (criativo.md, Reel 2): abertura "R$ 800 DE ENTRADA / ENTRA COMIGO →" + pino + whoosh · rótulo por cômodo quando aparece (BANHEIRO · COZINHA + LAVANDERIA · SALA) · stand "LAZER COMPLETO" · final "ME CHAMA NO DIRECT" + ding. Sem Story, sem legenda (não tem fala).

## Reel 3 · Passos (voz IA)
Base: voz `<job>/r3/edit/voz.mp3` (24,1s, edge-tts Antonio) + `voz.vtt` (tempos por frase). Story = still `C:\...\scratch\pp\folha\floyd\rosto2.jpg` com zoom lento 1.00→1.05 (não é vídeo, não mexe a boca).
Fundos: gancho = still do rosto tela cheia escurecido; passos = decorado `sdr/IMG_9389.mp4` em trechos diferentes; local = maquete `IMG_9399`; CTA = rosto still.
Efeitos (criativo.md, Reel 3 A): gancho "ALUGUEL → CHAVE" com seta ouro riscando "IMPOSSÍVEL" + tique · **escada de 3 degraus**, o pino sobe 1 degrau por passo; passo 2 mostra R$ 800 no degrau; passo 3 o topo vira porta que abre com flash branco (a transição especial) · "Parque Villa-Lobos · estação" etiquetas · CTA igual ao Reel 1.

## Quality gate (contact sheet 1fps, OLHE cada Reel)
Oswald carregou · acentos (É, Ã, Ç) · nenhum contorno · 1 card por vez no topo · Story só no meio do Reel 1 e 3 · legenda sem erro de grafia e sem tapar nada · pino nos 3 pontos · nenhum aviso/sigla na tela · imagem nítida (sem frame tremido parado).
Registre em `handoff/3-editor.md` (por Reel: arquivo, duração, LUFS, pico, contact sheet).
