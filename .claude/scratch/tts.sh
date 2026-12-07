set -e
J=~/Downloads/editonny/2026-11-06-atmosfera; mkdir -p $J
command -v uv >/dev/null || export PATH=$HOME/.local/bin:$PATH
uv tool install edge-tts 2>&1 | tail -2
export PATH=$HOME/.local/bin:$PATH
cat > $J/narracao.txt <<'T'
Apê novo a cinco minutos da USP... pra quem ganha até seis salários mínimos. Vem comigo.
Se você mora de aluguel aqui na Zona Oeste, sabe como é: todo mês o dinheiro vai embora... e nada fica pra você.
Olha essa cozinha... e essa varanda com vista pro verde! Essa é a planta de dois dormitórios com terraço.
O quarto das crianças, com beliche. E o casal, com espaço de verdade. E ainda vem piso laminado no quarto.
E o condomínio? Piscina adulto e infantil, academia, pet place, brinquedoteca... lazer completo.
UNIP a três minutos, USP a cinco, Villa-Lobos a nove. E é Cury: uma das construtoras mais premiadas do país.
É um apê HIS: renda familiar de até seis salários mínimos, com valores de até trezentos e oitenta e três mil. As vendas começaram agora em novembro.
Comenta ATMOSFERA, que eu te mando a simulação no direct.
T
edge-tts --voice pt-BR-AntonioNeural --rate=+8% -f $J/narracao.txt --write-media $J/voz.mp3 --write-subtitles $J/voz.srt
ffprobe -v error -show_entries format=duration -of csv=p=0 $J/voz.mp3
