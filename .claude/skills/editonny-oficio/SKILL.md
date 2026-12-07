---
name: editonny-oficio
description: O ofício do estúdio — trilho SEM FALHA pra produzir um Reel 9:16 com o editonny no WSL, em modo PREMIUM (cômodo em tela cheia + pessoa recortada), o único modo desde 2026-11-11. Carregar sempre que for editar um vídeo curto aqui. Tem o padrão travado (paleta dinamico + legenda Anton + grade de 9, formatos Tour/Story do corretor, SEM blur), o trilho de 9 etapas e, em arquivo separado, o log de armadilhas. (Antes se chamava editonny-modo-rapido.)
---

# Editonny — Trilho de produção

Reel vertical legendado. Quem dirige o conteúdo é a skill `direcao-video`; esta aqui é só **o ofício**.
Armadilhas que já queimaram dias: `armadilhas.md` (mesma pasta). Leia antes de rodar algo novo.

> **Premium é o único modo** (decisão do Felipe, 2026-11-11; o modo rápido foi excluído).
> Premium = cômodo em tela cheia + pessoa recortada na frente.
> **Vídeo de corretor** tem **2 formatos** (`modelos/modelo-video-corretor.md`, decisão fechada à parte; o material carimba qual na transcrição):
> **TOUR** (corretor gravou no decorado) = walk-and-talk full-frame + headline kinética 2 cores + legenda palavra-a-palavra + CTA "me chama no direct"; usa o premium **SEM** recorte (etapa 5) e **SEM** montagem person-sobre-cômodos (etapa 7). Ref. Floyd R2.
> **STORY** (só há clipe de celular) = recorte do corretor + decorado atrás + Story inset −4° + ESFERA do logo. É o ex-"formato D".

---

## 0. Padrão TRAVADO (não rediscutir)

> Precedência: o **quadro de decisões** (`TUDO DE IA/CLAUDE.md`) vence esta tabela. Se divergir, vale o quadro e esta tabela é corrigida.

| Item | Valor fixo |
|---|---|
| Formato | **9:16** (1080×1920) na **taxa de quadros do bruto** (gravou 60 → entrega 60; nunca reduzir fps — 19/11, Floyd: cair de 60→30 deixou o tour picotado). HDR→SDR ok, mas com `scale=...:flags=lanczos` |
| Estilo | **dinamico** (`project.json` `"style":"dinamico"`): fundo claro + azul-marinho `#14314e` + laranja `#e85d1a`; destaque `#ff7a1a`. Travado no STYLES do build.py |
| Legenda | **Anton** CAIXA ALTA, branca, contorno `#12243a` ~10px, palavra-chave em laranja, máx 14 car., **y≈1420** (quadro de decisões) |
| Fontes dos cards | **Oswald 700** (números, títulos, CTA) + **Barlow Condensed** (carimbo, etiquetas, mapa) |
| **Vídeo de corretor TOUR — FECHADO (01/12)** | **Fonte única: `modelos/modelo-video-corretor.md`** (bloco Tour). Corretor em **tela cheia** caminhando pelo decorado real (sem recorte, sem Story inset, sem esfera) + **headline kinética** enorme 2 cores com contorno (Oswald 700, topo, troca por beat) + **legenda palavra-a-palavra** branca (y≈1420) + CTA **"me chama no direct"** de rosto. Cores do **kit do empreendimento**. Ref. Floyd R2. Pula etapas 5 e 7 (ver bloco "Tour", seção 3·Tour) |
| **Vídeo de corretor STORY — FECHADO** | **Fonte única: `modelos/modelo-video-corretor.md`** (bloco Story). Resumo: rosto em tela cheia no **gancho** e no **CTA**; no **meio**: decorado/planta/gráfico/mapa de fundo + **Story do corretor** (vídeo dele 9:16 **210×373**, cantos arredondados, **−4°**, sombra, **SEM moldura de celular, barras ou ícone**, à **esquerda, y≈904–1300**). **ESFERA do logo** como fio (porta, metrô, fim). Animação por tipo de informação (estilos Lemo). Cores do **kit do empreendimento** (não a paleta dinamico). CTA único "Comenta <EMPREENDIMENTO> que eu faço a sua simulação". Script `.claude/scratch/serie/jcompst.py` |
| Formato STORY: picos e decorado (Felipe, 16/11) | **Picos de rosto:** 2–3 por Reel, 2–3 s cada, rosto em tela cheia no lugar do Story (o card do topo pode ficar), na reação mais forte: resposta ("consegue sim"), piada ("meu cachorro, meu gato"), detalhe surpresa ("bicicleta elétrica"), dado-chave ("100% financiado"). **CTA final sempre de rosto em tela cheia.** **Decorado:** usa o vídeo inteiro; tremido, pessoa no espelho, aviso de papel e marca no fundo NÃO descartam trecho. Faltou imagem: repete o trecho sem disfarce (sem espelho e sem zoom) OU desacelera, no máximo 0,75x, escolhendo o que fica mais confortável de assistir |
| Grade de 9 | cards no TOPO · rosto/gestos no MEIO · legenda EMBAIXO (ver CLAUDE.md) |
| Rosto | **SEM blur** (decisão do Felipe, 2026-11-05: custo alto; ele usa app próprio depois). Pessoa ~0.72 da altura o vídeo todo, na coluna central. No vídeo de corretor **Story**, quem aparece no meio é o **Story inset**; no **Tour** o corretor ocupa a tela cheia (sem recorte). A bolha redonda saiu |
| Áudio | loudnorm **−14 LUFS** (TP −1.0, LRA 11) |
| Avisos na tela | **NENHUM** (IA, ilustrativa, móveis, CRECI, fontes): o Felipe resolve pessoalmente (quadro de decisões) |
| Entrega | **1 arquivo**: crf17 preset slow (qualidade alta; tamanho livre — crf28 comprimia demais, 18/11). Sem amostra prévia: confiro frames (contact sheet 1fps) e entrego; Felipe corrige depois |

### Cards (PIECES nativos do build.py)
`label` · `stamp` · `checklist` · `steps` · `counter` · `notification` · `polaroid` · `inHand` · `hud` · `behindPerson` · `lettering`.
Schemas que PEGAM: counter usa **`finalValue`**; checklist usa **`items:[{text,at}]`** + `title`;
polaroid usa **`photos:[{file,at,captions,focus}]`**. Todo card leva **`"where":"top"`**.

### Regra de ouro dos cards
1. Card entra **no segundo da palavra** que ilustra. Nunca solto antes/depois.
2. **Um device por beat.** Polaroid OU checklist, não os dois dizendo a mesma coisa.
3. Card no topo mínimo ~1.2s. Um por vez (dois grandes empilham e invadem o rosto).
4. Nenhum aviso na tela (ilustrativa, IA, CRECI…): o Felipe resolve pessoalmente.

---

## 1. O trilho (9 etapas, ordem fixa)

Sempre rodar via arquivo `.sh` (LF), nunca inline:
```
wsl -d Ubuntu -- bash -lc 'cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch && tr -d "\r" < X.sh > /tmp/X.sh && bash /tmp/X.sh'
```
Projeto: `~/Downloads/editonny/<job>/project/v00N/project` (home WSL). Saídas nunca em `/tmp` (o WSL reinicia e apaga).

| # | Etapa | Quem | O que faz |
|---|---|---|---|
| 1 | **Transcrição do bruto** | editonny + Nicole | Se HDR/Dolby (.MOV iPhone): tonemap Hable ANTES (filtro em `armadilhas.md`). inspect → workspace init → transcribe `--language auto` no vídeo BRUTO. Nicole entrega a transcrição com timestamp e **negrito nas melhores frases** (nome, número, preço, prazo, dor, CTA) |
| 2 | **Direção** | Nicole | Lendo o texto bruto: gancho, ritmo, o que corta e o que mantém (skill `direcao-video`) |
| 3 | **Cortar** | editonny | cut (waveform/assemble/render/verify) → align_words → captions |
| 4 | **Transcrição lapidada + legenda + mockup** | Nicole + Felipe | Corrigir Whisper (`captions.py --replace "errado=certo"`), tirar alucinação ("Obrigado." no fim). Nicole monta o **mapa de efeitos** (fala → objeto animado, nível V2, seção 6) e Felipe aprova. Mockup com campos (seção 2) só pra texto fixo (preço, WhatsApp/CTA); marca também o **cômodo de cada trecho** |
| 5 | **Recorte da pessoa** | editonny | `person_cutout.py` (seção 3). Só depende do corte: pode rodar enquanto o Felipe aprova a etapa 4. Conferir cabelo, mãos, bordas |
| 6 | **Render base com cards** | editonny | `project.json` (blocks + animations `where:top`) → `python3 build.py compose` → `build.py hf render --quality draft --output renders/cards_vN.mp4`. Já leva `workspace revise --scope visual` + `confirm` se liberar cards |
| 7 | **Montagem no ffmpeg** | editonny | Fotos dos cômodos + `person.webm` em tamanho real + legenda refeita (seção 3). Nunca no HyperFrames |
| 8 | **Conferir frames** | Nicole | Contact sheet 1fps (`tile=10x6`): pessoa no meio, foto sincronizada, legenda ok. Só avança se passar o quality gate (seção 4) |
| 9 | **Acabamento e entrega** | editonny | loudnorm −14 + crf28 num passo de ffmpeg (seção 5), sem aviso na tela. Entrega 1 arquivo. Nada publicado sem "ok" do Felipe |

Jobs novos já nascem com `style:"dinamico"` + build.py travado e confirmam sem dor.
Se mudar `style`/build.py DEPOIS de confirmar → "Confirmation is stale": re-confirmar com
`scripts/reconfirm.sh` (atualiza o `settingsHash` em `edit/state.json`; depende só de `workflow` + `style` + `captions`).

---

## 2. Mockup de card (etapa 4)

Um bloco por card do vídeo (todos, inclusive WhatsApp/CTA), já preenchido, com tipo fixo e segundo de entrada.
Campos editáveis: tipo, texto principal (`*asterisco*` = laranja), linha de apoio/itens, legenda daquele momento.
Prévia ao vivo num celular 9:16 com a grade de 9. Avisa se o card passa de 28 caracteres ou a legenda de 14.
O texto aprovado entra direto no `project.json`.

---

## 3. Recorte e montagem (etapas 5 e 7)

Cena **`greenScreen`** + recorte `assets/person.webm` (modelo ONNX MediaPipe; `matte --check` = ready).
O recorte só depende do corte, então pode rodar junto com a aprovação da etapa 4 (custo: recortar o vídeo inteiro, não só os trechos de cômodo).

1. **Recorte** (~3 min por min de vídeo; conferir cabelo/mãos/bordas logo depois de gerar), de dentro do `project/`:
   `uv run --directory engine python tools/person_cutout.py --edit <EDIT_DIR> --start A --end Z`
   Gere com folga (A−0,5 / Z+0,5): o motor pede ~0,25s a mais no fim. Gera `assets/person.webm` + `person.json`.
2. **NÃO renderizar o premium no HyperFrames** (decodifica o webm com alfa: 59 min pra 59s).
   Trilho que funciona (~4 min): render base normal (fullscreen + cards, etapa 6) → `scratch/ff3.py` monta o trecho no ffmpeg:
   fotos dos cômodos (cover 1080×1920, uma por intervalo, sincronizada com a fala) + `person.webm` em **tamanho real (x=0,y=0)**
   por cima + legenda refeita em ASS (Anton 118, contorno `#12243a`, pos 540,1420) só no trecho.
   Sem contorno branco no recorte (Felipe dispensou: custo > ganho).
3. Se algum dia usar `blocks` com `greenScreen`: a chave é **`background`** (com `file` vira papel quadriculado) e `position:"center"` + `height:0.8`.

---

## 3·Tour. Vídeo de corretor TOUR (gravou no decorado)

O corretor **já é a imagem** — ele está fisicamente no decorado. Então o Tour **reaproveita o trilho, mas pula**:
- **Etapa 5 (recorte da pessoa)** — não há recorte; o bruto do decorado é o fundo.
- **Etapa 7 (montagem person-sobre-cômodos)** — não existe; a imagem é o próprio corretor andando.

Caminho do Tour:
1. **Corte** do bruto do decorado (etapa 3), mantendo o walk-and-talk fluido. Decorado tremido/espelho/marca no fundo não descarta trecho (igual Story); mapear trechos limpos por contact sheet 2fps se precisar (ver `armadilhas.md`, Matheus/Floyd 16–19/11).
2. **Headline kinética** no topo = **cena custom HyperFrames** (seção 6): letreiro grande, **2 cores com contorno** (cor do kit do empreendimento), uma frase-chave por beat, trocando no ritmo da fala. É o "device" do Tour (no lugar dos cards do premium).
3. **Legenda palavra-a-palavra** embaixo (Anton/Oswald, y≈1420).
4. **CTA** = rosto em tela cheia + "me chama no direct".
5. Acabamento igual (loudnorm −14, crf17).

Sem recorte, o Tour renderiza mais rápido que o premium (não decodifica webm com alfa). Entrega na taxa de quadros do bruto (gravou 60 → 60).

---

## 4. Quality gate (reprova = HOLD, regra 3 do CLAUDE.md)

- [ ] Topo limpo (1 card por vez, não invade o rosto).
- [ ] Rosto livre na fileira do meio; legenda embaixo, sem erro de Whisper.
- [ ] Cards sincronizados com a fala.
- [ ] Formato respeitado (o material carimba qual): **TOUR** = corretor em tela cheia no decorado + headline kinética 2 cores + legenda palavra-a-palavra + CTA "me chama no direct"; **STORY** = rosto cheio no gancho e no CTA + Story −4° à esquerda no meio + esfera. Nenhum aviso na tela nos dois.
- [ ] **Transição (só STORY, aprovada 26/11):** o match "Story → rosto" na entrada do CTA. A moldura do Story cresce até a tela cheia: −4°→0°, cantos 22px→0, a sombra some, 10 frames, ease in-out, fundo = último frame do meio congelado, sem SFX forte. Receita em `modelos/modelo-video-corretor.md` (bloco Story, "Transição padrão"), código em `.claude/scratch/serie/trans.py` (bloco `match`). **Punch-in e crash zoom estão proibidos** (testados e não aprovados). No Tour não se aplica (não há Story).
- [ ] Áudio −14 LUFS, voz nítida (áudio ruim reprova antes do mérito criativo).
- [ ] 1 arquivo final (<30MB), conferido em contact sheet 1fps.
- [ ] Nada publicado sem "ok" explícito do Felipe (regra 31).

---

## 5. Acabamento sem blur (etapa 9) — NÃO TESTADO

O `scripts/final.sh` antigo faz blur + aviso + áudio dentro do `face_blur.py`. Sem blur e sem aviso
(quadro de decisões), o passo vira um ffmpeg só (testar no próximo vídeo e corrigir aqui se precisar):
```
ffmpeg -y -i IN.mp4 \
  -af loudnorm=I=-14:TP=-1.0:LRA=11 -c:v libx264 -crf 28 -preset medium -movflags +faststart OUT.mp4
```
`scripts/face_blur.py` e o `final.sh` ficam só como referência, caso o Felipe religue o blur.

---

## 6. Efeitos ricos = cena própria do HyperFrames (V2, aprovado como direção)

Os PIECES nativos (label/counter/checklist) ficam simples demais. Pra "abusar" do HyperFrames:
uma **cena custom** em `compositions/scenes/<id>.html` (modelo: `.claude/scratch/v2fx.html`) cobrindo o vídeo
inteiro, registrada em `project.json` `"scenes":[{"file":...,"start":0,"end":DUR}]` com `animations: []`.
- Um grupo por beat no topo (0–670px): letreiro cinético, prédio subindo andar por andar, etiqueta pendular,
  moedas caindo + cadeado, donut %, calendário de parcelas, prédio acendendo + confete, gráfico de barras + linha.
- Trilha da jornada fixa no rodapé (preenche o terço vazio).
- Obrigatório: `window.__timelines["<id>"] = tl;` com o id literal. Aleatório só com seed (frame determinístico).
- Contador: texto inicial "R$ 0" (senão aparece o valor final antes de contar).
- Fonte horizontal: crop lateral (tira marca d'água/QR) + vídeo na fileira do meio; cut com `-g 30` (keyframes).
- Whisper formata dinheiro errado ("R$300,00"): conferir tokens com R$ e corrigir em `corrections`.
