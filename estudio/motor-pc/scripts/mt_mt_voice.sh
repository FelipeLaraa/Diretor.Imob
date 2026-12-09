set -e
W=~/Downloads/editonny/2026-11-26-matheus-serie/work03
mkdir -p $W/tts ~/Downloads/editonny/2026-11-26-matheus-serie/contact ~/Downloads/editonny/2026-11-26-matheus-serie/handoff
cd $W
cat > lines.txt <<'EOT'
Já gasto muito todo mês. Cabe uma parcela de oitocentos reais?
Cabe. E não precisa ganhar mais.
Olha pra onde o seu dinheiro já vai.
Delivery: trezentos reais.
Rolê do fim de semana: quatrocentos.
Corrida de aplicativo: cem.
Somou? Oitocentos.
É só tirar de onde já sai.
Com oitocentos reais, você começa a entrada do seu apê.
Me chama no direct.
EOT
i=1; rm -f tts/*
while IFS= read -r L; do
  n=$(printf "%02d" $i)
  ~/.local/bin/edge-tts --voice pt-BR-AntonioNeural --rate=+0% --text "$L" --write-media tts/$n.mp3
  ffmpeg -y -loglevel error -i tts/$n.mp3 -ar 44100 -ac 1 -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse" tts/$n.wav
  echo $n $(ffprobe -v error -show_entries format=duration -of csv=p=0 tts/$n.wav)
  i=$((i+1))
done < lines.txt
