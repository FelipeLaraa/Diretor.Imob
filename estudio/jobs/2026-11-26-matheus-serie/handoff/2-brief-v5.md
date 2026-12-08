# Handoff 2 → editor · Série Matheus v5 (30/11) · voz 1,25x, 30–40 s

Job: `~/Downloads/editonny/2026-11-26-matheus-serie/` (pastas workNN com os scripts da versão anterior: audio2.py, comp2.py, vjoin.py, wh.py, frames/, tts/).
Roteiro aprovado pelo Felipe (NÃO mudar texto): `~/Downloads/editonny/marcas/matheus/roteiros/NN-*.md` (v5; a versão anterior está em `.md.bak-v4`).

## O que muda em relação à v4
1. **Voz IA a 1,25x:** edge-tts `pt-BR-AntonioNeural --rate=+25%` (não usar atempo depois). Uma fala por arquivo, pontas de silêncio aparadas, respiro ~0,2 s entre falas. Nenhum buraco de voz > 0,3 s.
2. **Roteiro mais longo (11–15 falas):** a peça final tem que ficar entre **30 e 40 s** (voz medida a 1,25x dá 30–36 s + card final). 1 fala = 1 movimento novo na tela; cada fala nova ganha a cena descrita na coluna "tela". Nada de tela parada nem papel vazio.
3. **Mantém o mundo visual da v4 de cada peça** (mesmo estilo Lemo, stickman, paleta, fonte, câmera). Estende a cena; não troca de estilo.

## Padrão que continua valendo
- 1080×1920, 30 fps (cena animada), crf17, −14 LUFS, pico −1 dBFS. Mesma trilha da v4 da peça, abaixo da voz. SFX 1 por efeito (whoosh, pop, tique, ding, moeda), sempre abaixo da voz.
- Legenda palavra por palavra = fala; conferir no Whisper do áudio final (os números falados por extenso aparecem como número na legenda quando a v4 fazia assim).
- Sem corte seco. Card final **só letras** (handoff/3-editor-cards-finais.md): "COMENTA" / PALAVRA em tomate / linha Barlow.
- Sem avisos de conformidade na tela.

## 4 ajustes apontados na v4 (entram agora)
- **01:** etiquetas maiores e mais grossas no zoom-out; nas estações/cards escrever "FIM DE SEMANA" por extenso (a palavra do CTA continua FDS).
- **06:** nada de vazio em cima: subir a maquete / ocupar o topo.
- **11:** selo "AO VIVO/ANÁLISE" fora da área da barra do Instagram (margem segura: 220 px no topo, 380 px embaixo, 120 px à direita).

## Lições da 01 v5 (HOLD na 1ª passada — conferir em toda peça)
- Fundo só papel na tela toda: nada de faixa azul/sobra de bar.png ou do decorado da v4 na base.
- Legenda com opacidade cheia em TODA fala (nada de legenda fantasma em transição).
- Nada passa da margem segura (120 px nas laterais, 220 px no topo, 380 px embaixo) — nem etiqueta, nem card, nem nome de estação.
- Topo nunca vazio: em zoom-out, a fileira de cima recebe card/contador.
- Pausas internas do TTS (ponto, vírgula, dois-pontos) passam de 0,3 s: corte cada fala nas frases e apare pra ≤0,25 s ANTES de montar a cena. Meça com silencedetect -35 dB d=0.3 no stem da voz.
- Texto que sai de quadro sai inteiro (nada de "DA" fantasma na borda).
- Card final: espaço entre linhas, acento nunca encosta na linha de cima. Durante o card NÃO tem legenda embaixo (o card substitui a legenda da última fala); as 3 linhas ficam sólidas em ≤0,3 s; linha do tempo/traços saem inteiros antes.
- Número que não está no roteiro (ex.: valores de extrato) só se for coerente com a fala; reportar na entrega pra Nicole validar.
- Render em background morre quando o wsl.exe termina: rodar o render num script em foreground (com `wait`) e ESPERAR dentro da mesma execução até o mp4 final existir.
- Não rodar script do WSL via `bash -s` com stdin (o ffmpeg come o resto do script): gravar em /tmp e rodar com `< /dev/null`. No Git Bash, MSYS_NO_PATHCONV=1.
- Card do topo não fica meio vazio esperando a palavra (ex.: só "CABE NO" por 1,3 s): entra completo ou com a palavra-chave já visível.
- Legenda é a camada de cima: nenhum flash/overlay cobre a legenda, e nenhuma palavra falada fica sem legenda (conferir buraco de legenda no Whisper por palavra).
- O contact final é SEMPRE gerado do mp4 final, nunca de um render anterior.
- Python com numpy: ~/.local/share/editonny/engine/.venv/bin/python. Modelos v5 aprovados: work01v5, work02v5, work03v5.

## Entrega por peça
- Antes de sobrescrever, mover o mp4 v4 pra `~/Downloads/editonny/2026-11-26-matheus-serie/v4/`.
- Saída no mesmo nome `NN-*.mp4` na pasta do job + contact sheet `contact/NN.jpg` (1 quadro por fala).
- Grava `handoff/3-editor-NN-v5.md`: duração, LUFS, pico, maior silêncio, nº de falas e a conferência Whisper (legenda = fala).
- Não publica nada.
