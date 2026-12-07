export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor; mkdir -p $J/edit $J/handoff
which edge-tts || ls ~/.local/bin | grep -i edge
T="Apartamento novo na Barra Funda, perto do metrô, pra quem ganha de três a seis salários mínimos. É o Parque das Perdizes, lançamento da Cury. Fica perto da estação Palmeiras-Barra Funda: metrô, trem e rodoviária no mesmo lugar. Tem planta de um e dois dormitórios, com terraço, e opção com suíte. No condomínio: piscina, beach tennis, sauna, academia, pet place e churrasqueira. E na região, o Parque da Água Branca. Quando pegar a chave, a parcela troca o aluguel. Não soma. As vendas acabaram de abrir. Comenta PERDIZES que eu faço a sua simulação."
edge-tts --voice pt-BR-AntonioNeural --rate=+8% --text "$T" --write-media $J/edit/voz.mp3 --write-subtitles $J/edit/voz.vtt 2>&1 | tail -2
ffprobe -v error -show_entries format=duration -of csv=p=0 $J/edit/voz.mp3
head -30 $J/edit/voz.vtt
