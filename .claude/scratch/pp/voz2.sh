export PATH="$HOME/.local/bin:$PATH"
J=$HOME/Downloads/editonny/2026-11-11-parque-das-perdizes-corretor; mkdir -p $J/edit $J/handoff
T="Ganha de três a seis salários e quer sair do aluguel? Olha esse apê novo na Barra Funda, perto do metrô. É o Parque das Perdizes, lançamento da Cury. Fica perto da estação Palmeiras-Barra Funda: metrô, trem e rodoviária no mesmo lugar. Tem planta de um e dois dormitórios, com terraço, e opção com suíte. No condomínio: piscina, beach tennis, sauna, academia, pet place e churrasqueira. E na região, o Parque da Água Branca. Quando pegar a chave, a parcela troca o aluguel. Não soma. As vendas acabaram de abrir. Comenta PERDIZES que eu faço a sua simulação."
edge-tts --voice pt-BR-AntonioNeural --rate=+8% --text "$T" --write-media $J/edit/voz.mp3 --write-subtitles $J/edit/voz.vtt 2>&1 | tail -2
# video preto 1080x1920 com a voz, pro transcritor/motor
ffmpeg -y -v error -f lavfi -i color=c=black:s=1080x1920:r=30 -i $J/edit/voz.mp3 -shortest -c:v libx264 -crf 30 -c:a aac -b:a 192k $J/edit/voz.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $J/edit/voz.mp4
cp /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/pp/roteiro.md $J/roteiro.md
python3 /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/tools/painel.py set 2026-11-11-parque-das-perdizes-corretor --etapa 1 --emp "Parque das Perdizes" --modo corretor --nota "visual aprovado (Fraunces, sem contorno); voz IA Antonio"
