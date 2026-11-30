# Armadilhas que já queimaram tempo (NÃO repetir)

## Ativas (trilho sem blur)

| Problema | Causa | Solução |
|---|---|---|
| `$VAR` vira vazio, `mkdir ''`, "No such file" | inline wsl + acento no path (`vídeos`) + `\|` embaralha no Git Bash→wsl | **sempre .sh via /tmp** + glob `TUDO*/Editony*` |
| render_cut "Dynamic Dolby metadata" | fonte HDR/Dolby Vision | pré-converter SDR (filtro abaixo) |
| "Transcription language conflicts" | `--language pt` | usar `--language auto` |
| "Additional scenes/animations were not confirmed" | gate do workflow gerenciado | `workspace revise --scope visual` + `confirm` |
| "Confirmation is stale" | mudou `style`/build.py depois de confirmar | `scripts/reconfirm.sh` |
| Fotos não aparecem em tela cheia | scene `"contain"` só borra a foto ATRÁS da pessoa | usar **polaroid** (card no topo) ou scene `"evidence"` com file |
| Aviso no meio do rosto | label do editonny com `where:bottom` cai no centro | queimar via **ffmpeg drawtext** no rodapé |
| `numpy ModuleNotFoundError` no render | passo de áudio roda em python do sistema | ignorar; o vídeo sai inteiro. Normalizar áudio no acabamento |
| Arquivo >30MB não vai pro celular | limite do SendUserFile | sempre crf28 |
| Premium travou/lento | HyperFrames decodifica webm com alfa (59 min pra 59s) | render base com cards + `scratch/ff3.py` (~4 min) |
| Saída sumiu | gravou em `/tmp` e o WSL reiniciou | gravar em `~/Downloads/editonny/` |

Filtro SDR (tonemap Hable):
`zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`

## Só se o Felipe religar o blur (desativado em 2026-11-05)

Pipeline: `scripts/face_blur.py IN OUT "DRAW"` com venv `~/.face-blur`. Ver `[[face-blur-pipeline]]` na memória.

| Problema | Causa | Solução |
|---|---|---|
| OpenCV sem `CascadeClassifier` | OpenCV 5 | `opencv-python-headless==4.10.0.84` |
| Blur travou 1h+ | GaussianBlur sigma gigante (kernel ~780px) | encolher ROI ~10px e ampliar |
| Blur comeu a legenda / cards | caixa grande sem limite | clamp `TOP=H*0.42, BOT=H*0.64` |
| Blur fraco (reconhecível) | small ~22px | small ~10px (`sc=rw//10`) |
| Rosto vaza no premium | `position:right` / escala menor tira o rosto da fileira do meio | recorte em tamanho real (x=0,y=0) |

Detalhes: detecta em escala reduzida (DS=0.35, haar alt2 + profile, ~2.5 min/59s); máscara oval com borda macia; trava no último rosto se perder detecção.

## 2026-11-11 · Parque das Perdizes (voz IA, cena única HyperFrames)
- Classe `.cap` na cena some: o `index.html` do motor tem `.cap` global (opacity 0 + contorno). Usar outro nome (`.lg`).
- Filtro SVG com `objectBoundingBox` apaga linha horizontal (caixa de altura zero). Usar `filterUnits="userSpaceOnUse"`.
- `compose` exige `edit/transcripts/cut.json`: em job só de voz, copiar `transcripts/voz.json` pra esse nome.
- Fundo verde borrado engole mapa/linha verde: mapa vai em fundo liso (musgo) com linha creme.

## 2026-11-12 · Floyd Reels 2 e 3
- Whisper em voz IA transcreve "Um:/Dois:/Três:" como "1./2./3." com tempo errado: conferir com `silencedetect` e corrigir words.json à mão.
- loudnorm TP=-1.5 ainda estoura pico no aac (-0,3 dBFS medido): usar TP=-2.5 e medir o arquivo final.
- Elemento navy sobre fundo navy some (pino sobre degrau/painel): degrau e painel em azul #2F6FA8; pino acima do painel no DOM.
- `replace` do 1º match em string de estilo pode cair no elemento errado: conferir o id antes (apagou o risco do "IMPOSSÍVEL").
- Maquete IMG_9399 tem placa "...Villa-Lobos" na guarita: não usar (cliente não quer empreendimento identificado).
- Clipes curtos (2,5 s) viram 3,3 s com setpts=/0.76 + fps=30 (câmera lenta aceitável em pan lento).
- Python do Git Bash é stub do Windows: rodar python sempre dentro do WSL.
- Em script, `S=$(ls -d .../TUDO*/Editony*/...)` tem espaco no path: usar sempre "$S/arquivo" entre aspas.
- loudnorm de 1 passada em mistura com trecho só de trilha estourou pico (+2,5 dBFS): usar 2 passadas (measured_*) + alimiter (Floyd Reel 3 v5).

## Mix de Reel com voz só no fim (Floyd R2 v2, 12/11)
- `adelay` + `apad` no filtro de áudio do cut.mp4 saiu errado (voz no início, render do HyperFrames sem voz). Para voz que entra tarde: `anullsrc` + voz + `anullsrc` com `concat=n=3:v=0:a=1`, e confira com `silencedetect` no cut.mp4 e no v.mp4 que a voz está onde deve.
- `loudnorm` (1 ou 2 passadas) numa mistura com trilha longa e voz curta (LRA > 11) cai em modo "dynamic" e levanta a trilha a ~voz. Use ganho linear: meça I com `ebur128`, `volume=(-14-I)dB`, `alimiter=limit=0.7` (o AAC ainda estoura ~1 dB sobre o limiter). Meça voz e trilha em janelas de 0,6 s com ebur128 para ver a diferença real.
- Ducking: `sidechaincompress=threshold=0.015:ratio=10:attack=15:release=400`, chave = áudio do cut.mp4 (só a voz), antes de misturar com o áudio do render.
- Não use `/tmp` com nomes curtos (a.sh, e.sh...) quando há outros editores no mesmo WSL/Git Bash: o /tmp é compartilhado e eu quase sobrescrevi o script de outro. Use o scratchpad.

## 2026-11-16 - Matheus (4 Reels formato D, sem recorte)
- Git Bash converte `/mnt/...` em path do Windows: chamar `wsl -d Ubuntu -- bash -c "bash /mnt/c/.../x.sh"` (aspas) ou script wrapper; python do Windows nao existe, usar `~/.face-blur/bin/python` (cv2/PIL) e `~/.local/share/editonny/engine/.venv/bin/python` (faster_whisper).
- cv2 seek exato: transcodar o bruto com `-g 1 -crf 10` (intra-only) antes; `set(POS_FRAMES)` cai no quadro certo.
- Whisper quebra "R$ 350" em "R" "$" "350," e "100" "%": juntar tokens antes de agrupar legenda; regex de dinheiro precisa de re.I.
- Whisper nao mede pausa: timestamp de palavra nao acha silencio. Corte por energia (RMS 10ms, quieto = P10+9 dB, run >=0.26s) alem do gap entre palavras; silencedetect -38 dB nao detecta (ruido do quarto > -38).
- Mesma fala, 3 decodificacoes diferentes do Whisper ("4.708 mil", "R$4,7 mil a R$8 mil", "R$4.700 a R$8.000"): numero ambiguo precisa de ouvido humano, nao rodar de novo achando que resolve.
- Cartoes: Chromium headless-shell (~/.cache/hyperframes/chrome) tira PNG RGBA com --default-background-color=00000000.
- Corte de numero: o Whisper junta numero + "reais" no mesmo token ("R$800,") e o fim do token cai ANTES do fim da fala ("oitocentos reais" continua ~0,3 s). Cortar no fim da palavra do Whisper comeu "reais" (Reel 3, versao das 20:24). Regra: nenhum corte pode cair dentro de palavra; achar o fim pela ENERGIA (primeira pausa >=60 ms depois do fim do token, ate +0,5 s), nao pelo timestamp. Se nao houver pausa (numero emendado com "ta?"), minimo de energia numa janela de +-0,03 s do ponto combinado.
- Todo numero falado (500 reais, 350, 300, 1.200, 4.700 a 8.000) precisa ser conferido inteiro no audio FINAL por Whisper isolado do trecho (clipe com 0,7 s antes e 1 s depois, beam 10). Script: numchk.py (lista numero, tempo no audio final, texto isolado). Conferir tambem que cada juncao de corte cai em silencio (qa.py: joins_in_speech vazio).
- Gaguejada ("a-a Allianz") aparece no Whisper como uma palavra curta de 0,5-0,6 s e na energia como rajadas separadas por vales de -40 dB: cortar a repeticao (spec.FORCE_CUTS).
- SFX/trilha: a trilha cobre buraco no silencedetect; medir pausa na voz isolada (r*_voice.wav). SFX com pico -14 dBFS (voz com pico ~-3), tique -13 (dura 70 ms); ducking por envelope da voz (-7 dB, ataque 15 ms, soltura 400 ms).
- Decorado em tela cheia (Matheus, 16/11): tour de mao tem avisos de papel na parede, pessoa no espelho e quadros tremidos; mapear tempos limpos por contact sheet 2 fps + Laplaciano/movimento antes de usar, e cortar com crop (aviso na borda) em vez de descartar. Clipe curto (1-3 s) em loop: variar espelhando/zoom. Render com leitura aleatoria de mp4 intra-only fica ~3x mais lento (9 min p/ 4 Reels).
- Scratchpad compartilhado entre agentes: nomes curtos (cp.sh) foram sobrescritos por outro agente e o render nao rodou; usar prefixo proprio (mt_*).

## 2026-11-26 · Matheus série "A conta que ninguém te mostra" (peças 02 e 03, sem rosto, voz IA)
- Animação sem HyperFrames: página HTML com `window.render(t)` determinística + puppeteer-core (`~/.npm/_npx/*/node_modules/puppeteer-core`, chrome-headless-shell de `~/.cache/hyperframes/chrome`) tirando PNG com alfa (`omitBackground`), 10 processos em paralelo (~1 min p/ 750 frames); ffmpeg junta bg + overlay. Legenda no mesmo HTML (sombra dupla igual ao kit).
- python do Git Bash é stub do Windows: rode `python3` dentro do WSL, mesmo para editar arquivo do scratchpad. `bash -c "bash ~/x.sh"`: com `~` fora das aspas o Git Bash expande para C:/Users.
- `cat > arquivo` sem heredoc no Git Bash trava esperando stdin (e `find /` estoura o timeout de 120 s).
- edge-tts em frase com ponto: pausa interna de ~0,5 s. `silenceremove=stop_periods=-1:stop_duration=0.16:stop_silence=0.08` por fala + gap 0,04 s deixa o maior silêncio ~0,25 s (silencedetect -40 dB).
- Whisper em voz IA escreve "oitocentos reais" como "R $ 800" (3 tokens, o último com fim zerado): para sincronizar legenda use o início do token "R" e o fim da fala (vtimes.json), não o timestamp do "800".
- Tour do decorado do Matheus (WhatsApp 576x1024, 30 fps): corpo dele no espelho do banheiro em src 19,4–21,4 s e a partir de ~32 s. Em série sem rosto: encerrar o tour antes (02 termina em 19,3 s) ou cobrir com card opaco (03: painel a 93% até 15,6 s). Desfoque retangular fica feio, não usar.
- Tour mais curto que a voz: desacelerar no máx 0,75x e suavizar com `framerate=fps=30` (blend); acelerar usa só `fps=30`.
- Trilha do acervo: `~/.local/share/editonny/visuals/library/music/upbeat/upbeat-blue-skies.mp3` (não sintetizar). Mix: voz -14 LUFS sozinha, trilha -28 LUFS sozinha, ducking -7 dB, -4 dB no CTA, depois ganho linear até -14 + alimiter 0,84 (pico final ~-1,2 dBFS).
- Cartão de CTA em tela cheia: o mesmo texto na legenda e na pílula repete; no CTA o cartão grande (y 700–1200, Oswald 120 px + bloco creme 700x140 pro @) e SEM legenda.
- Ícone iso em SVG: calcule y' = (x+y)*0.5*s − z*s e confira o viewBox; copo com base em y'=158 num viewBox de 150 saiu cortado.
- Rolagem de dígitos com stagger por coluna: com `q = p*1.35 - i*0.18` a última coluna nunca chega a 1 (ficou "7.80⁰" torto). Use `q = clamp(p*1.6 - i*0.2)` (até 4 colunas) e rode a rolagem em ≤6 quadros (0,17–0,2 s) para o número não parecer congelado no meio; confira com tile de quadros consecutivos (peça 04).
- Número grande "R$ 7.800" em Oswald 300 px passa de 1000 px: usar 260 px (colunas de 120 px) para caber em 952 px.
- Chip que viaja até o prédio: coloque no DOM depois do prédio, senão o prédio cobre o chip e sobra só a ponta.

## 2026-11-26 · Matheus peça 05 (transit-map, 100% animada, sem decorado)
- Câmera sobre o papel em CSS 3D no Chromium: `perspective` no pai e, no filho, `translate(âncora) rotateX(tilt) rotateZ(rot) scale(z) translate(-foco)` com `transform-origin:0 0`; o foco segue a ponta da caneta (posição amostrada de `getPointAtLength` em keyframes a cada 0,3 s, interpolados em Hermite). Papel enorme (5600x8200) para nunca aparecer a mesa, mesmo com zoom 0,62 e tilt 36 graus. Renderiza em ~4 min para 700 quadros (10 processos).
- Textura de papel: gerar um PNG 512 de ruído (feTurbulence com stitchTiles, alfa) uma vez e usar como background repetido; filtro SVG vivo sob transform 3D re-rasteriza todo quadro. Listras de baseFrequency "0.012 0.5" parecem madeira: não usar.
- Grão (ffmpeg `noise`) em fundo de papel inflou o crf17 de 41 MB para 231 MB: sem grão no master.
- Legenda branca sobre papel claro some: faixa escura (gradiente espresso) de y≈1100 até o fim atrás da legenda.
- Número/etiqueta novo entrando sobre o anterior (peça 04, "R$ 800" sobre "7.800"): o anterior sai/escurece ANTES de o novo entrar.
- Elemento ancorado à direita do papel (plaquetas da obra) cortado na borda da tela: o foco da câmera tem que ficar ao centro do bloco inteiro (checar a largura em px da tela).

## 2026-11-26 (rodada carrosséis viram vídeo: 01, 06, 09, 11, 12)
- `setStick(...)` força `style.opacity=1` no grupo do boneco: se você quer esconder/desvanecer o boneco (fila de stickmen), ponha a opacity DEPOIS do `setStick`, senão ele fica na tela pra sempre (11, fila).
- Temas no `mt_asmP.py`: `dark` (maquete branca, 06) e `blue` (blueprint, 09). Cor dos prédios vem de `CRE`, `STROKE`, `WC`, `WC0` (mutar no js da peça), não de filtro CSS (filtro grayscale mata o tomato).
- Folha do papel acaba em x=4100: card final com centro > 3550 mostra a borda do papel (12 foi refeita em x=3500).
- Telestrator: HUD (selo AO VIVO/ANÁLISE) entra com `insertAdjacentHTML` no `#hud`; `innerHTML` apaga a legenda. Selo a y>=190, nunca sobre o balão.
- Tempo do mundo congelado: `tw(t)` desconta as janelas de freeze; só o que é "ação" usa tw, traço de marcador usa t real.
- Etiqueta de estação não pode ficar no mesmo x do boneco: boneco para em estação+170..230.
